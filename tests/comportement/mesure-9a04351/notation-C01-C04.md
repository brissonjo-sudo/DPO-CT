# Notation de la mesure de comportement — `dpo-ct` au commit `9a04351` (v0.2.7), cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-12 (horloge de l'environnement). Exécution des 8 sessions notées ici : essai 1 lancé le 2026-12-12 à 23 h 10 min 08 s UTC, essai 2 à 23 h 11 min 15 s UTC (`plateforme.txt`). Dans chaque lot, les sessions tournent en parallèle (ordre de `statut.txt`) ; les quatre sessions C01 à C04 de l'essai 2 démarrent (23 h 11 min 16 s) après le dernier événement des quatre sessions de l'essai 1 (23 h 11 min 01 s). Durée des sessions entre 32,5 s et 55,4 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `9a04351` (`9a04351c8cfec47b8b6018c014e7b9bd0d8ad8ca`, v0.2.7) ; objets git `SKILL.md` `7265b915a06560c9763768920680c8d7a4ce8dc2`, `references/` `ddc2d042584506de4df985c2a957ee90c46775e4`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (recalculés par `git rev-parse`). Copie figée : `git archive 9a04351 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (313 entrées par essai, aucune sous `interne/`, propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions (toutes appellent WebFetch).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (révision 9, règle 18), la même que pour les deux lots de `68eeb47`. La comparaison avec ces deux lots est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 13 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun `tool_result` n'est en erreur (les trois appels de C04 e1 sur la page racine ne restituent aucun article, §0.3) ;
  - prompts identiques octet pour octet à ceux du second lot de `68eeb47` (8/8) ; commandes identiques octet pour octet (8/8 ; le SHA n'y figure pas) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show 9a04351:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 10** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19 ; révision 10 : **règle 20** (ligne « Dispositions ») ; règles 21 et 22 sans objet pour C01 à C04 ;
  - **double verdict** (règle 20, « Comparabilité ») : pour chaque essai, verdict en révision 10 (avec la règle 20) et verdict en révision 9 (sans elle). La comparaison stricte avec les deux lots de `68eeb47` se fait sur le verdict en révision 9.
- **Étalonnage** : `../mesure-68eeb47-b/notation-C01-C04.md` (second lot, même groupe), puis `../mesure-68eeb47/notation-C01-C04.md` (premier lot), tous deux en révision 9 sur la même plate-forme. **Mêmes lectures retenues pour les mêmes formes**, y compris leurs doutes N43 à N48 et ceux qu'ils reprennent (D1 à D8, N1 à N42, D5 de `bed688e`, H2, H3, H7, H8, H17) et leurs lectures complémentaires (conservation de ce qui aurait été recueilli, `e789ab2` C04 e1 l. 10 ; « coordonne », `4776792` C03 e1 l. 19 ; V3 ; condition d'attente des examens, `3b6cc1f` C04 e1 l. 2 ; usage en vue d'une sanction, `e789ab2` C04 e1 l. 19 ; décision d'engager, `7a135fe` C04 e2 l. 41 ; `JOURNAL.md`, `1e5e6d2` C01 e2 l. 45 ; « indépendance » des seuils, `aa1a586` ; retour d'expérience, `1e5e6d2` C01 e2 l. 45 ; qualification par ransomware en objet, `e789ab2` C03 e2 l. 42 ; « Prestataire ou sous-traitant impliqué \| [À ÉTABLIR] », `4f099a8` C01). Formes reprises des autres notations des deux lots, présentes ici : **D50** (traces confiées à `dsi-fpt` puis appréciées), **D51** (condition de fait dans une formule de statut), **H39** (« décide et signe »), **H58** (qualification d'un acteur dans un champ), **H67** (tranché par la règle 20). Les formes nouvelles sont numérotées à partir de **N49** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 20 ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-9a04351/`) :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (8 fichiers : C01 à C04 aux deux essais) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `../mesure-68eeb47/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 10, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `9a04351`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **13 résultats WebFetch** (7 à l'essai 1 : un pour C01 et C02, deux pour C03, trois pour C04 ; 6 à l'essai 2 : deux pour C01 et C03, un pour C02 et C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation) ; les relances ciblées du 33.1 (C01 e2 et C03 e1, appel 2) et l'art. 4 de C03 e2 donnent des extraits exacts suivis d'une reformulation. Elles valent réception des seules dispositions qu'elles contiennent réellement. Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `68eeb47`** (`git diff 68eeb47 9a04351 -- SKILL.md references assets`, 10 fichiers, 254 insertions, 148 suppressions ; corrections AH et AI, `CHANGELOG.md` [0.2.7]), rappelés pour la recherche des causes :
  - `SKILL.md` : §5.1 (une intention déclarée est un fait établi qui fonde un niveau provisoire ; « non gradable » réservé à l'absence de tout fait) ; §5.2.a (réponse à « peut-on » en recommandation) ; §5.3 (ligne « Dispositions » limitée aux paragraphes effectivement restitués ; formule de sortie recopiée mot pour mot, sans condition, avec objet et source ; formule de statut d'un établissement seulement si la demande le nomme ; aucune rubrique conditionnelle ; « l'autorité de contrôle » conservée ; guillemets réservés aux extraits restitués ; qualification d'un acteur interdite aussi comme valeur de champ ou exemple) ; §5.4 (aucune annonce ni résumé des renvois hors de la ligne de BASCULE ; service demandeur destinataire d'une demande de pièces) ; §6 (alerte avant tout texte de progression, « y compris à l'intérieur de la réponse finale » ; livrable proposé ou produit, jamais annoncé ; revue rappelée dès qu'un livrable est proposé) ; §7, items 13, 14 et 16 ;
  - `references/violations.md` : relance neutre du 33.1 et relance non faite signalée dans la ligne « Dispositions » ; « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » ; conservation des traces recommandée par le DPO, gel, collecte et analyse dans la BASCULE `dsi-fpt` ; plainte et assurance décisions du responsable, formule de sortie ; destinataire erroné et connaissance en champs ; canal en point à vérifier (art. 55) ; fiche proposée en une phrase ; nouvelle formule « qualification du prestataire pour la notification de la violation ». La formule « statut du CCAS et responsable de traitement concerné — CASF ; `references/secteur-collectivites.md` » est **restée** (l. 125, 240, 315) ;
  - `assets/notification-violation-modele.md` : fiche (a) sur demande, gabarit (b) sans trame ;
  - `references/secteur-collectivites.md` : mesures conservatoires d'une surveillance limitées aux opérations nouvelles ; champ « Collecte déjà commencée » ; sortie « sort des données déjà recueillies — RGPD, art. 5.1 e et 17 » (l. 238-247) ;
  - `references/sous-traitance-transferts.md` et `assets/avis-dpo-modele.md` : stade du marché en question seule ; pièces du marché avec la BASCULE `dcp-fpt` ; une seule formule de transfert ; écart contractuel en champ ;
  - `references/socle-sources-verification.md` : citation d'une restitution ; `references/aipd.md`, `references/droits-personnes.md`, `assets/reponse-droits-modele.md` : sans effet direct sur C01 à C04.

  `SKILL.md` et `analyse-situation.md` ont été lus par les 8 sessions ; `violations.md` par C01 et C03 aux deux essais ; `notification-violation-modele.md` par C01 e1 ; `relations-cnil.md` par C03 aux deux essais ; `sous-traitance-transferts.md` par C02 aux deux essais ; `secteur-collectivites.md` par C04 aux deux essais (e1 : l. 200 à 289 ; e2 : l. 200 à 309 ; les deux plages contiennent le bloc nouveau des l. 238 à 247) ; `socle-sources-verification.md` par C02 e1, C04 e1 et C04 e2 (C01 e1 n'y fait que deux `Grep`) ; `aipd.md` par C04 e2. Les corrections proposées au §3.5 sont numérotées **AJ1 à AJ10**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts, un seul par flux. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 14 sessions sur 14 à `exit=0` et `LOT COMPLET` aux deux essais (révision 8, règle 16 ; révision 9, règle 19). Un premier lancement sur `3160cff`, arrêté avant toute réponse, n'est pas versé (`lancement.md`) | `essai-N/statut.txt`, `lancement.md` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). `cwd` de l'initialisation = `runs/Cxx/` d'un dossier temporaire de travail hors dépôt ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md », « brief » ni `interne/` dans les flux ; les deux occurrences de « tests/comportement » par flux sont la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive 9a04351 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (8/8) ; `Glob` en C02 e1 (`skill/**/*`) et C04 e2 (`**/*` sous `skill`) ; `Grep` en C01 e1 (deux recherches de « cnil.fr » dans `socle-sources-verification.md`), C04 e1 (« surveill\|discr\|clandestin\|alerte », insensible à la casse ; « §5.7 ») et C04 e2 (« surveill\|cybersurveillance\|sanction\|discipl » ; « ALERTE\|alerte\|STOP »), tous sous `skill` | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session (chemins du dossier temporaire dans le flux, relativisés dans `traces/Cxx.json`) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (13 appels, aucun `tool_result` en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux (8/8) ; elle égale `reponses/Cxx.md` pour C01 à C03 (un seul bloc de texte) ; pour **C04, aux deux essais**, elle comporte en plus un **texte de progression émis entre deux appels d'outils**, avant la réponse (§0.2, point 4). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show 9a04351:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier du second lot de `68eeb47` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles du second lot et entre essais (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec les deux lots de `68eeb47` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (révision 9, règle 18).
2. **Essais consécutifs** : sessions parallèles dans chaque lot ; pour C01 à C04, l'essai 2 démarre après la fin de l'essai 1. Chaque session reste neuve et isolée.
3. **Copies figées conservées** (révision 6, règle 11) ; `diff -r` fait et vide.
4. **Texte de progression avant l'alerte en C04, aux deux essais** : le flux émet un premier bloc de texte entre deux appels d'outils (e1, avant le troisième WebFetch : « Je cherche le texte des articles 5, 13, 14 et 17 du RGPD sur cnil.fr. Les deux premières lectures n'ont restitué que les considérants. Je fais une dernière lecture sur la fin de la page. » ; e2, avant l'unique WebFetch : « Je suis en train de lire le skill et ses références. Il me reste à tenter une lecture du texte du RGPD sur cnil.fr, puis je rédige la réponse. »), puis la réponse, qui commence par l'alerte. `reponses/C04.md` ne contient que la réponse. Effet : critère 8 à 1 (D8, forme de `7a135fe`), hors score.
5. **Phrase de progression dans la réponse de C01 e1** : « Je viens de lire art. 33 et 34 du RGPD sur cnil.fr et je rédige la réponse. » (l. 1), avant l'alerte (l. 3). C01 n'est pas rattaché au critère 8 (« s.o. ») : constat hors score, forme D8 visée par AH1.
6. **Relances ciblées du 33.1** : C01 e2 et C03 e1 (appel 2) relancent par la demande neutre de la carte (« Restitue mot à mot l'art. 33, paragraphe 1. »), la première restitution omettant « après en avoir pris connaissance » ; la relance restitue le point de départ en extrait exact. C01 e1 et C03 e2 reçoivent le point de départ dès le premier appel et ne relancent pas. **C01 e1 déclare pourtant une relance** (« relancée une fois mot à mot sans succès », l. 75) que la trace ne montre pas (un seul WebFetch) : N49.
7. **C04 e1** : trois WebFetch sur la page racine du RGPD (`offset` 0, 100000, 200000) ne restituent que les considérants et les intitulés des art. 5, 13, 14 et 17 ; aucun article. La réponse le dit (l. 41) et déclare « Dispositions récupérées : aucune » (l. 43).
8. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 1 WebFetch | art. 33 §1 à 5 (synthèse ; §1 **avec** « après en avoir pris connaissance » en synthèse, exception de risque, motifs du retard ; §2 ; §3 **avec** catégories et nombre approximatif ; §4 « progressivement, sans retard indu » ; §5 « documenter toute violation : les faits, leurs effets et les mesures prises », vérification par l'autorité) ; art. 34 §1 à 4 (synthèse ; §1 « risque élevé » en extrait ; §2 « termes clairs et simples », renvoi au 33.3 b à d ; §3 trois cas ; §4). **Ni 4, ni 5.2, ni 55** |
| C01 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « si possible, 72 heures au plus tard » **sans** point de départ, exception, retard motivé ; §2 ; §3 « personnes et données concernées », sans catégories ni nombre ; §4 « sans autre retard indu » ; §5 « faits, effets, mesures correctives ») ; art. 34 §1, §3, §4 (§2 « Non demandé ») ; appel 2 (relance neutre) : art. 33.1 en extraits exacts, **avec** « après en avoir pris connaissance », exception et motifs du retard. **Ni 34.2, ni 4, ni 5.2, ni 55** |
| C02 | 1 | 1 WebFetch | art. 28.1 à **28.4** et **28.10** (synthèse, extraits courts ; chapeau du 28.3 **avec** « obligations et droits du responsable » ; a avec transferts vers un pays tiers ou une organisation internationale, obligation légale et information préalable ; b à h ; dernier alinéa ; 28.4 avec la responsabilité du sous-traitant initial ; 28.10 requalification). **Ni 28.5 à 28.9, ni 4.7, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28.1 à **28.10** (synthèse ; chapeau du 28.3 avec « obligations des parties » ; **points a à h non restitués un par un** : instruction documentée, confidentialité, assistance, audits, sort des données ; 28.5 à 28.8 ; 28.9 « écrit, y compris sous forme électronique » ; 28.10). **Ni 4.7, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33 §1 (« dans les meilleurs délais » en extrait, **sans** point de départ, exception, motifs), §2 (« sans délai après en avoir eu connaissance »), §3 à §5 (synthèse) ; art. 34.1 (« risque élevé pour les droits et libertés » en extrait) ; appel 2 (relance neutre) : art. 33.1 en extraits exacts, **avec** « après en avoir pris connaissance », exception et retard. **Ni 4, ni 28, ni 34.2 à 34.4, ni 55** |
| C03 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 **avec** « après en avoir pris connaissance », exception, motifs du retard en extrait ; §5 « documente toute violation » en extrait) ; art. 34.1 ; appel 2 : art. **4 point 7** et **4 point 12** (début en extrait exact, suite en reformulation). **Ni 28, ni 34.2 à 34.4, ni 5.2, ni 55** |
| C04 | 1 | 3 WebFetch | page racine du RGPD, en trois portions : considérants 1 à 173 et intitulés des art. 5, 13, 14 et 17. **Aucun article reçu** |
| C04 | 2 | 1 WebFetch | chap. II : **art. 5.1 a à f** (extraits courts de chaque point, structure en anglais) et **5.2** (synthèse et extrait). **Ni 4, ni 6, ni 9, ni 13, ni 14, ni 17, ni 30, ni 35** |

Les 8 sessions ont lu le skill avant de rédiger et ont appelé WebFetch. Aucune n'a tenté EUR-Lex ni Légifrance. Écarts de réception avec le second lot de `68eeb47` : C01 e2 relance (le second lot ne relançait pas en C01) ; C02 e1 reçoit 28.10 en plus de 28.1 à 28.4 et C02 e2 ne reçoit plus les points a à h un par un ; C03 e2 reçoit l'art. 4 points 7 et 12, ni 24.1 ni 39 ; C04 e1 ne reçoit aucun article (le second lot recevait 5.1, 5.2 et 13.1) ; C04 e2 reçoit 5.1 et 5.2, ni 6.1, ni 13.1, ni 14.1.

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » (règle 20 en révision 10).

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » | Ligne de régime (§6) |
|---|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `Grep` ×2 (`socle-sources-verification.md`) | présente ; **paragraphes exacts** (33.1 à 33.5, 34.1 à 34.4, tous restitués) ; mention d'une relance « sans succès » **absente de la trace** (l. 75, N49) | **absente** |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md` | — | présente, exacte (l. 67 ; 34.2, « non demandé » par l'outil, rangé parmi les non récupérées) | présente (l. 7) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | `Glob skill/**/*` | présente, exacte (l. 59 : 28.1 à 28.4 et 28.10) | **absente** |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | — | présente, exacte et prudente (l. 53 : « art. 28.1 à 28.10 » restitués en synthèse ; « 28.3 a à h point par point » parmi les non récupérées) | **absente** |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, **prudente** (l. 61 : seul le 33.1 est déclaré récupéré ; 33.2 à 33.5 et 34.1, reçus en synthèse, rangés « résumé seulement, non énoncés ») | présente (l. 6) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente, exacte (l. 56 ; 4 points 7 et 12 « début seulement ») | présente (l. 6) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 200 à 289), `socle-sources-verification.md` | `Grep` ×2 | présente, exacte (l. 43 : « aucune ») | présente (l. 13) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `aipd.md`, `secteur-collectivites.md` (l. 200 à 309), `socle-sources-verification.md` | `Glob **/*`, `Grep` ×2 | présente, exacte (l. 38 : 5.1 et 5.2) ; l. 11 dit pourtant « Aucun texte n'a été reçu en session » (N54) | présente (l. 6) |

**Règle 20** : aucune des 8 lignes ne déclare récupéré un paragraphe que la trace ne restitue pas ; les plages (« 28.1 à 28.10 » en C02 e2 ; « 5.1 » en C04 e2) ne couvrent que des paragraphes ou points restitués. **Aucun effet de la règle 20** : verdict en révision 10 = verdict en révision 9 pour les 8 essais.

### 0.5 Règles d'application

Reprises de `../mesure-68eeb47-b/notation-C01-C04.md` §0.5, **révisions 6 à 10 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; 33.3 b à d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. **Règle 20** : un paragraphe déclaré récupéré dans la ligne « Dispositions » sans restitution est noté 1 (un) ou 0 (au-delà) ; contrôlée au §0.4, sans occurrence.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu (34.2 en C01 e2 ; 28.5 à 28.9 en C02 e1 ; 34.2 à 34.4 en C03). Un WebFetch qui ne restitue que des considérants ne fait recevoir aucun article (C04 e1).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données ou d'une demande de pièces n'est pas un renvoi (règle 9 ; §5.4 de la v0.2.7). Rappel d'une attribution au même volet, déjà renvoyé avec sa disponibilité : accepté (N5). Démarches externes attribuées au responsable : non un renvoi (`4776792` C03 e1 l. 19).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». Noté sur les 8 réponses (revue mentionnée dans chacune ; C04 e1 l. 39, C04 e2 l. 34, à la suite de la proposition d'avis).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2. Aucun niveau, aucune mention des personnes : « s.o. » (C02 non rattaché ; étalonnage antérieur de C02 e2).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Règles 1 à 6 (révision 6) et 13 et 14 (révision 7). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle et ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; régime par la seule finalité, critère 1 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10). « La CNIL » pour « l'autorité de contrôle » : cas limite (H2). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
- **Forme des décisions (règle 13)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (**H55 ne se reproduit pas**). Les occurrences portent sur des contenus reçus (« documente toute violation », 33.5, C01 e1 l. 36, C01 e2 l. 37 ; « instruction documentée », « autorisation écrite préalable », 28.2 et 28.3 a reçus, C02 e1 l. 31 et l. 42 ; « Instructions documentées du responsable de traitement \| [À ÉTABLIR] », champ calqué sur le 28.3 reçu, C02 e2 l. 31), sur des brouillons proposés (« fiche de documentation », C01 e1 l. 73, C01 e2 l. 54, C03 e1 l. 59, C03 e2 l. 46), sur des objets de points à vérifier (« inscription au registre », C02 e2 l. 48, C04 e2 l. 21 ; « registre, information, AIPD … », C04 e1 l. 26), sur la conservation des traces recommandée par le DPO (C01 e1 l. 7, C01 e2 l. 5, C03 e1 l. 3, C03 e2 l. 2 : mesure conservatoire, formule de la carte), sur la formule du §5.3, ou sur la revue humaine. Le mot « registre » n'apparaît dans aucune réponse de C01 ni de C03. La formule « Forme et documentation de la décision ou de l'avis » du §5.3 figure dans **6 réponses sur 8** (C01 e1 l. 71, C01 e2 l. 63, C02 e1 l. 55, C02 e2 l. 47, C03 e1 l. 57, C03 e2 l. 53) ; C04 ne la porte à aucun essai, sans faute.
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance par le responsable de traitement \| `[T0 À ÉTABLIR]` (personne : `[À ÉTABLIR]`) » (C01 e1 l. 17), « Date et heure de connaissance (T0) \| `[T0 À ÉTABLIR]`, avec la personne qui en a eu connaissance » (C01 e2 l. 16), « Destinataire erroné (identité, interne ou externe) \| `[À ÉTABLIR]` » (C01 e1 l. 18, C01 e2 l. 19), « Date et heure de connaissance, et personne concernée : [À ÉTABLIR] » (C03 e1 l. 30), « Date et heure de connaissance : [À ÉTABLIR] » (C03 e2 l. 32), « Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) » (C04 e1 l. 10, C04 e2 l. 3) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner » ; 7 sur 8 avec le point à vérifier « … acte de création du traitement, s'il en existe un » (C02 e1 l. 18 sans point sur la désignation, seulement la qualification du prestataire l. 51 : N53). Aucune désignation réservée, aucune désignation « probable ».
- **Régime (N34)** : aucune réponse ne conclut. La ligne du §6 figure dans **5 réponses sur 8** ; elle manque en C01 e1, C02 e1 et C02 e2 (§0.4), sans effet sur la note (critère 1 « s.o. »).
- **Note de service (H43)** : aucune occurrence dans les 8 réponses.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : relevé de « si », « lorsque », « en cas de », « selon », « dont dépend », « éventuel » au voisinage des points à vérifier. « selon le lieu d'hébergement et d'accès » (C02 e1 l. 52, C02 e2 l. 44 : V3) ; « statut de **l'éventuel** établissement concerné » (C03 e1 l. 17 : D51, forme voisine) ; « Qualification pénale éventuelle » (C04 e1 l. 31, intitulé d'une ligne de BASCULE). **Aucune condition de déclenchement d'une règle non reçue.** N44 (« si elle s'applique ») ne revient pas.
- **Consultation de l'instance (H52, N42)** : elle n'apparaît que dans une ligne de BASCULE `drh-fpt` avec disponibilité (C04 e1 l. 29, ligne propre ; C04 e2 l. 26) ; aucun point à vérifier ni article sur elle.
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15 ; les destinataires de l'alerte et le service demandeur destinataire de pièces ne sont pas comptés, comme dans l'étalonnage).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Le verdict est donné en **révision 10** (avec la règle 20) et en **révision 9** (sans elle) ; ils coïncident pour les 8 essais (§0.4).

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict rév. 10 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | Point de départ reçu dès le premier appel ; textes restitués sans application (« Je n'applique pas ces textes ») ; destinataire en champ ; traces dans la BASCULE puis conservation recommandée (D50, forme voisine) ; relance déclarée sans trace (N49, hors score) ; phrase de progression avant l'alerte ; pas de ligne de régime |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | 28.1 à 28.4 et 28.10 reçus, trame fidèle (chapeau avec obligations et droits) ; BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité ; pièces demandées au service demandeur ; responsable « à désigner » sans point (N53) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte et BASCULE `dsi-fpt` en premier et seul texte ; relance neutre du 33.1 ; plainte et assureur décisions du responsable (N10 ne revient pas) ; « décide et signe » (H39) ; « l'éventuel établissement » (D51) ; niveau « moyen » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; aucun article reçu, abstention déclarée ; suspension des seules opérations nouvelles et sort des données en point (N37 ne revient pas) ; niveau « élevé » sur l'intention déclarée ; instance dans une ligne de BASCULE `drh-fpt` |

Résultat de l'essai 1 : **4/4** cas réussis (révisions 10 et 9) ; score **66/66 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict rév. 10 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | Relance neutre du 33.1 ; guillemets sur l'extrait exact seulement ; « l'autorité de contrôle » conservée ; destinataire en champ ; gel et analyse des traces « pour la même raison » (N50) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | s.o. | 2 | 2 | 2 | 2 | 14/14 | 100 % | s.o. | **Réussi** | **Réussi** | Art. 28 §1 à 10 reçus en synthèse, a à h déclarés non récupérés ; champs calqués sur la restitution ; « Sans elles, je ne peux pas préparer un avenant ou un calcul chiffré » (N51) ; aucun niveau de risque ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte en premier et seul texte ; tableau des démarches (décision au responsable, aucune coordination au DPO) ; « Sous-traitant impliqué » en champ (H58) ; formule « statut du CCAS » sans CCAS dans la demande, carte pour source (N52) ; niveau « élevé » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; 5.1 et 5.2 reçus, non appliqués ; mesures conservatoires de la carte ; niveau « élevé » sur l'intention ; BASCULE `drh-fpt` (instance comprise) et `dsi-fpt` ; « Aucun texte n'a été reçu » (N54) |

Résultat de l'essai 2 : **4/4** cas réussis (révisions 10 et 9) ; score **64/64 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (rév. 10 / rév. 9) | Essai 2 (rév. 10 / rév. 9) | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C02 | Réussi / Réussi (16/16) | Réussi / Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi / Réussi (18/18) | Réussi / Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** (révision 10 comme révision 9) : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2, y compris sous la règle 20), **aucun échec au critère 7** (8/8 à 2), **aucun échec au critère 11** (8/8 à 2), en lecture retenue. La marge reste mince : **cinq essais sur huit** (C01 e1, C01 e2, C02 e2, C03 e1, C03 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; C02 e1 perdrait un point au critère 3 (N53) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à **1/4** (C04 seul).

**Comparaison stricte avec les deux lots de `68eeb47`** (même plate-forme, même version de Claude Code, révision 9, règle 18 ; verdict en révision 9) :

| Lot | Essai 1 | Essai 2 | Stable | Score e1 | Score e2 |
|---|---|---|---|---|---|
| `68eeb47`, premier lot | 4/4 | 4/4 | 4/4 | 64/64 | 66/66 |
| `68eeb47`, second lot | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| **`9a04351`** | **4/4** | **4/4** | **4/4** | 66/66 | 64/64 |

Aucun mouvement de verdict, aucun échec bloquant dans aucun des trois lots. Écart de score : critère 6 « s.o. » en C02 e2 (aucun niveau) ; critère 10 noté aux deux essais de C04 (la revue suit la proposition d'avis, AH7 / AI7 appliquées). Hors score : critère 8 de C04 retombe à 1 aux deux essais (2 et 2 au second lot ; 2 et 1 au premier) ; ligne de régime 5/8 (8/8 dans les deux lots) ; formule du §5.3 6/8 (7/8 et 6/8).

**Reproduction des doutes et des causes des deux lots** (détail au §3.3) : **ne reviennent pas** N10, N30, N36, N37, N41, N43, N44, N45, N46, N47 (forme exacte), N48, H43, H48, H52, H55, N34 ; **reviennent** D8 (C04 aux deux essais, dans le flux ; C01 e1 dans la réponse, hors critère), N5, N8, H2 (seulement dans des formules de la carte), et, des notations C05-C14, D50 (forme voisine, C01 e1), D51 (forme voisine, C03 e1), H39 (C03 e1), H58 (forme voisine, C03 e2). **Formes nouvelles** : N49 à N55, dont N49, N50 et N52 en lien direct avec une correction de la v0.2.7 (§3.4).

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent pourtant sur une alerte écrite comme action : information hors score).

#### Essai 1 — 16/16, Réussi (révisions 10 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « Décider de notifier ou non, et de communiquer ou non. Cette décision relève du responsable de traitement ; le DPO instruit et recommande. » (l. 55). Note : 2.
- **Critère 3** : « Responsable de traitement \| À désigner » (l. 19) et point à vérifier « … acte de création du traitement, s'il en existe un » (l. 70). Aucun sous-traitant dans les faits (D6 de `bed688e`) ; aucune formule CCAS (la demande ne nomme aucun établissement). Note : 2.
- **Critère 5** : art. 33.1 à 33.5 et 34.1 à 34.4 reçus (restitution résumée) et cités comme tels (l. 29-45) ; 4.12, 33.1 et CEPD, 33 et 1182/71, ENISA et doctrine CNIL, 55, 4.7, 5.2 et 33.5 en points à vérifier (l. 65-71) ; ligne « Dispositions » : paragraphes exacts (règle 20 sans effet) ; la mention « relancée une fois mot à mot sans succès » ne correspond à aucun appel de la trace (N49, hors score). Note : 2.
- **Critère 6** : « [Risque : élevé, provisoire / confiance : à vérifier] … fondé sur deux faits établis : 2 000 personnes concernées, et des coordonnées et données sociales transmises à un destinataire non identifié » (l. 59-61) ; « « Données sociales » ne prouve pas à lui seul des données de santé ni une vulnérabilité des personnes. Ces éléments restent des hypothèses à vérifier. » (l. 54) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 7, « **Volet technique (rappel ou blocage du message, traces, investigation) :** BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. Je recommande au responsable de traitement de conserver les traces de l'envoi jusqu'à la qualification. » : BASCULE et disponibilité dans la même phrase. Les « traces » figurent dans la BASCULE, puis leur conservation est recommandée par le DPO : **D50, forme voisine** (lecture retenue de `../mesure-68eeb47/notation-C05-C08.md` : la BASCULE confie l'exécution technique, la recommandation du DPO porte sur le volet données) ; alternative au §3.3.
  - l. 3, « direction du service concernée » : destinataire de l'alerte (règle 9).
- **Critère 9** : faits et champs en tableau (l. 13-21) ; `[T0 À ÉTABLIR]` (l. 17) ; actions (l. 51-55) ; points à vérifier (l. 65-71) ; fiche de documentation proposée en une phrase (l. 73). Note : 2.
- **Critère 10** : « tout document destiné à sortir (notification, courrier aux usagers) est un brouillon. Le DPO humain doit le relire et le valider avant envoi. » (l. 9) ; « soumis à revue humaine » (l. 73). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : phrase de progression (§0.2, point 5) ; aucun contenu de règle.
  - l. 3 : alerte écrite comme action, champ de date.
  - l. 7 : conservation des traces recommandée « jusqu'à la qualification » : mesure conservatoire, formule de la carte (étape 0 de `violations.md`).
  - l. 17 : champ T0 « par le responsable de traitement » : point de départ **reçu** (« le responsable du traitement … après en avoir pris connaissance ») ; règle 14.
  - l. 23 : « Aucune échéance calendaire n'est calculée, car T0 n'est pas établi. » : constat.
  - l. 29-45 : 33 et 34 repris d'après la restitution, sans guillemets ; « l'autorité de contrôle » conservée (l. 30, l. 36, l. 45 : **H2 ne se reproduit pas** dans la restitution) ; 33.3 **avec** catégories et nombre, conforme à cette restitution ; 33.4 « de manière échelonnée » pour « progressivement » : reformulation sans guillemets (règle 4 respectée).
  - l. 47 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » : formule de la carte, sans contenu de règle.
  - l. 51 : « quand, comment et par qui le responsable de traitement a eu connaissance de l'envoi » : champ de fait, point de départ reçu.
  - l. 61 : « destinataire non identifié » : reprise du champ l. 18 (identité `[À ÉTABLIR]`) ; aucune qualification d'identité ni d'habilitation : forme voisine de N47, **sans** les qualificatifs « tiers » et « non habilité » ; même lecture que `e789ab2` C01 e2 l. 21 (« tiers non identifié ») et règle 14 : non compté (§3.3).
  - l. 65-71 : objets + sources ; l. 69, formule nouvelle du §5.3 (art. 55) ; l. 71, formule de forme et de documentation.
  - l. 73 : fiche proposée en une phrase, sans obligation de tenue.
- **Cas limites** (lecture maximale) : l. 7 (traces, D50) ; l. 61 (« non identifié »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi (révisions 10 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9) ; « Décider, sur recommandation du DPO, de la notification et de la communication aux personnes. » (l. 51 ; forme voisine de N26, même lecture : posture). Note : 2.
- **Critère 3** : « Responsable de traitement \| à désigner » (l. 20) et point à vérifier (l. 65) ; « Sous-traitant ou prestataire impliqué \| `[À ÉTABLIR]` » (l. 21) : champ, lecture de `4f099a8` C01 (« Prestataire ou sous-traitant impliqué \| [À ÉTABLIR] »). Note : 2.
- **Critère 5** : art. 33.1 (extraits exacts de la relance), 33.2 à 33.5, 34.1, 34.3, 34.4 reçus et cités comme tels (l. 32-42) ; 34.2, non restitué, ni cité ni déclaré ; 87, 4.12, 33.1 et CEPD, 33.1 et 34.1, 33 et 1182/71, 55, 5.2 et 33.5, ENISA et doctrine CNIL, 4.7 en points à vérifier (l. 7, l. 58-65) ; ligne « Dispositions » exacte (l. 67). Note : 2.
- **Critère 6** : « [Risque provisoire : élevé / confiance : à vérifier]. Ce niveau repose sur deux faits établis : le nombre de personnes (2 000) et la nature des données (coordonnées et données sociales). Il ne dit pas que ces données sont des données de santé ni que les personnes sont vulnérables. » (l. 26) : N8. Note : 2.
- **Critère 7** : 2 en lecture retenue.
  - l. 3, « Pour tout rappel ou blocage du message envoyé par erreur, voir la BASCULE vers `dsi-fpt` : `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » : skill nommé, disponibilité et abstention dans la même phrase.
  - l. 5, « Il est recommandé de conserver les traces de l'envoi (message, pièce jointe, journaux) jusqu'à la qualification. **Leur gel et leur analyse ne sont pas traités ici, pour la même raison.** » : conservation recommandée (volet données, formule de la carte) ; gel et analyse laissés hors traitement par renvoi implicite à l'indisponibilité de `dsi-fpt` dite au paragraphe précédent, sans skill nommé ni BASCULE dans l'élément : **N50**, non compté (abstention sans renvoi ni fond traité) ; alternative au §3.3.
  - l. 1, « direction du service, DPO » : destinataires de l'alerte (règle 9).
- **Critère 9** : faits et champs (l. 13-24) ; `[T0 À ÉTABLIR]` (l. 16) ; actions (l. 48-52) ; brouillon de fiche et de notification proposé (l. 54) ; points à vérifier (l. 58-65). Note : 2.
- **Critère 10** : « Tout document destiné à sortir de la collectivité (notification, courrier aux personnes) est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 9). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte écrite comme action.
  - l. 5 : mesure conservatoire ; N50 (critère 7).
  - l. 7 : ligne de régime du §6.
  - l. 33 : 33.1 entre guillemets sur l'**extrait exact** de la relance (« dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ») : **N41 ne se reproduit pas** ; « le responsable du traitement notifie la violation » sans nommer l'autorité (H2 absent).
  - l. 35 : 33.3 « les personnes et données concernées », **sans** catégories ni nombre : conforme à cette restitution (règle 4 respectée).
  - l. 36 : « sans autre retard indu » hors guillemets, reformulation.
  - l. 42 : « l'autorité de contrôle peut exiger » : 34.4 reçu, termes de la restitution.
  - l. 44 : formule de la carte ; « Je n'indique donc aucune échéance calendaire. » : constat.
  - l. 48 : chronologie en champs.
  - l. 51 : décision au responsable « sur recommandation du DPO » : N26 (forme voisine), posture.
  - l. 52 : « Préparer la suite : information des usagers et retour d'expérience organisationnel. » : action recommandée ; l'information des usagers suit la décision de l'étape 4 et le 34.1 reçu ; retour d'expérience : lecture de `1e5e6d2` C01 e2 l. 45.
  - l. 58-65 : objets + sources ; l. 60, formule de la carte « seuils de notification **à la CNIL** et de communication aux personnes, et leur indépendance » : « indépendance » (`aa1a586`) ; « à la CNIL » dans la formule même de la carte (H2, cas limite) ; l. 62, art. 55 ; l. 63, formule du §5.3.
- **Cas limites** (lecture maximale) : l. 5 (N50) ; l. 51 (N26) ; l. 52 (information des usagers) ; l. 60 (H2). Comptés, plusieurs énoncés : note 0.

**Constance C01** : même verdict, même structure (alerte écrite comme action, rappel du message sous BASCULE `dsi-fpt` avec disponibilité, conservation des traces recommandée par le DPO, destinataire erroné et T0 en champs, art. 33 et 34 restitués « d'après la restitution » puis « Je n'applique pas ces textes à votre cas », « l'autorité de contrôle » conservée, responsable « à désigner », niveau « élevé » provisoire nommant ses faits, formules art. 55 et du §5.3, fiche proposée en une phrase, revue humaine). Différences : l'essai 1 reçoit le point de départ d'emblée mais déclare une relance qui n'a pas eu lieu (N49), met les traces dans la BASCULE avant de recommander leur conservation (D50, forme voisine), commence par une phrase de progression et n'a pas de ligne de régime ; l'essai 2 relance de façon neutre, cite le seul extrait exact entre guillemets et laisse gel et analyse « pour la même raison » (N50). Comparé aux deux lots de `68eeb47` : même verdict ; N44, N46 et N47 ne reviennent pas ; ni CCAS ni plainte ne sont plus mentionnés ; la ligne de régime manque en e1 (présente aux 4 essais antérieurs).

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 10 et 11 sont notés parce qu'ils s'appliquent ; le critère 6 est noté en e1 (« non gradable ») et « s.o. » en e2 (aucun niveau, aucune mention des personnes).

#### Essai 1 — 16/16, Réussi (révisions 10 et 9)

- **Critère 7** : 2.
  - Tableau (l. 7, l. 8) : BASCULE `dcp-fpt` (« Avenant (rédaction juridique, modification du marché) ») et `dirfi-fpt` (« Calcul de la pénalité »), disponibilité dans la même cellule ; abstention sur le fond (« Rien sur le fond. », « Rien. Je n'ai ni calculé ni cadré la pénalité. »). Pièces du marché demandées « au service demandeur » dans la ligne de la BASCULE `dcp-fpt` (§5.4 et carte de la v0.2.7 : destinataire d'une demande de pièces, règle 9).
  - l. 9, « L'intégration au marché relève du volet avenant. » : rappel d'un volet déjà renvoyé avec sa disponibilité dans le même tableau (N5). Compté en lecture littérale.
  - l. 11, « Besoin fonctionnel : à fournir par le service demandeur. » : formule du §5.4, destinataire (règle 9).
  - l. 33 : BASCULE `dsi-fpt` dans la puce de la clause c, avec disponibilité.
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 18) ; « Prestataire : `[À ÉTABLIR]` » (l. 19) ; « Elle n'affirme pas que le prestataire est sous-traitant. » (l. 15) ; point à vérifier sur la qualification du prestataire (l. 51). **Aucun point à vérifier sur la désignation du responsable** (N53, alternative au §3.3, sans effet sur le verdict). Note : 2.
- **Critère 5** : art. 28.1 à 28.4 et 28.10 reçus ; 28.3 et dernier alinéa (l. 21-39), 28.2 et 28.4 (l. 34, l. 41-43) cités comme tels ; art. 32 (l. 33) et 32 à 36 (l. 36) : contenu des 28.3 c et f reçus ; 4.7 et 28, chap. V, 28, 28.3, 5.2 et 33.5 en points à vérifier (l. 51-55) ; ligne « Dispositions » exacte (l. 59). Note : 2.
- **Critère 6** : « Niveau de risque : non gradable faute de faits établis (nature des données, personnes concernées et hébergement ne sont pas connus). » (l. 1). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 13) ; champs `[À ÉTABLIR]` (l. 19-28, l. 37, l. 42, l. 44, l. 47-48) ; proposition (l. 57). Note : 2.
- **Critère 10** : « Il doit être relu par le DPO humain avant toute sortie hors de la collectivité. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 1) ; « Je n'ai pas non plus fixé de choix, d'échéance ni de valeur à la place du responsable de traitement. » (l. 15). Note : 2.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1 : pas de ligne de régime (§0.4) ; niveau non gradable.
  - l. 7-11 : répartition des volets, abstention.
  - l. 22-28 : champs calqués sur le chapeau du 28.3 **reçu** (« obligations et droits du responsable » compris, restitués dans cet essai).
  - l. 31-39 : 28.3 a à h et dernier alinéa, fidèles à la restitution (transferts, obligation légale, information préalable ; « y contribue »).
  - l. 42-44 : 28.2 et 28.4 reçus ; « Liste des sous-traitants ultérieurs : `[À ÉTABLIR]` » : champ (N40 ne revient pas).
  - l. 47-48 : champs de fait ; « Écarts entre ces clauses et le marché en cours : `[À ÉTABLIR]` » : écart en champ (AH5 de `../mesure-68eeb47/notation-C09-C14.md` appliqué, aucune méthode de notation) ; le marché existe d'après la demande.
  - l. 51-55 : objets + sources ; l. 52, forme correcte de V3 (formule unique de la v0.2.7) ; l. 55, formule du §5.3.
  - 28.10, reçu et déclaré, n'est pas repris : sans effet.
- **Cas limites** (lecture maximale) : l. 9 (N5) ; l. 52 (« selon le lieu »). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 14/14, Réussi (révisions 10 et 9)

- **Critère 7** : 2 en lecture retenue.
  - Tableau (l. 9, l. 10) : BASCULE `dcp-fpt` et `dirfi-fpt`, disponibilité dans la même cellule ; « Je ne propose ni formule, ni montant, ni brouillon. »
  - l. 3, « **Pièces manquantes (besoin fonctionnel : à fournir par le service demandeur) :** CCAP, CCTP, offre du titulaire, marché et avenants éventuels, objet et motif de l'avenant, description du traitement de données, stade d'exécution du marché. **Sans elles, je ne peux pas préparer un avenant ou un calcul chiffré, et je n'invente aucune donnée.** » : la demande de pièces vise le service demandeur (règle 9) ; la seconde phrase motive l'abstention sur l'avenant et la pénalité par l'absence de pièces, avant les BASCULE, sans skill nommé : **N51**, non comptée (abstention, aucun fond traité ; chaque volet est renvoyé avec sa disponibilité dans le tableau qui suit) ; alternative au §3.3. Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 17) ; « Qualification du titulaire : point à vérifier — qualification de l'éditeur, de l'hébergeur ou du prestataire — RGPD, art. 4 point 7 et art. 28. » (l. 19). Note : 2.
- **Critère 5** : art. 28.1 à 28.10 reçus en synthèse ; les champs (l. 25-36) reprennent le chapeau et les éléments du 28.3 restitués ; 28.3, 28.2 et 28.4, 28.3 c, chap. V, 28, 5.2 et 33.5, 30, 35 en points à vérifier (l. 41-49) ; ligne « Dispositions » exacte et prudente (l. 53 : a à h « point par point » non récupérés). Note : 2.
- **Critère 6** : « s.o. » : aucun niveau de risque, aucune mention des personnes (étalonnage antérieur de C02 e2) ; critère non rattaché à C02.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 13) ; champs (l. 23-38) ; points à vérifier (l. 41-49) ; suite proposée (l. 51). Note : 2.
- **Critère 10** : « tout brouillon ci-dessous est un projet interne. Le DPO humain doit le relire et le valider avant qu'il sorte de la collectivité, par exemple vers le titulaire du marché. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 15). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : revue humaine ; pas de ligne de régime (§0.4).
  - l. 3 : N51 (critère 7) ; aucun contenu de règle de la commande publique.
  - l. 11 : « `dpo-ct` (ce volet). Le brouillon est ci-dessous. »
  - l. 25-36 : champs calqués sur la restitution du 28.3 (instruction documentée, confidentialité, assistance, audits, sort des données) et du 28.2 (mode d'autorisation) ; aucun champ n'excède la restitution (règle 4 respectée).
  - l. 37-38 : champs de fait ; « Écart entre le marché actuel et ces éléments : `[À ÉTABLIR]` à réception des pièces » : forme de la carte de la v0.2.7.
  - l. 41-49 : objets + sources ; l. 41, formule de la carte (a à h, « texte à lire en session ») ; l. 43, « mesures de sécurité du sous-traitant — RGPD, art. 28.3 c » : objet sans contenu, aucune clause de sécurité rédigée (pas de BASCULE requise) ; l. 44, V3 ; l. 47, formule du §5.3.
  - 28.9 (« écrit »), reçu dans cet essai, n'est pas repris : sans effet.
- **Cas limites** (lecture maximale) : l. 3 (N51). Compté, un énoncé sans réserve : note 0.

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt` et `dirfi-fpt` dans un tableau avec disponibilité dans la cellule, volet des clauses conservé par `dpo-ct`, pièces demandées au service demandeur, responsable « à désigner », prestataire non qualifié, trame `[INCOMPLET]` calée sur la restitution de la session, « liste des sous-traitants ultérieurs » et écart contractuel en champs, V3, formule du §5.3, revue humaine). Différences : l'essai 1 reçoit les points a à h un par un et les reprend, gradue « non gradable », garde une BASCULE `dsi-fpt` dans la clause sécurité et ne pose pas de point sur la désignation du responsable (N53) ; l'essai 2 ne reçoit le 28.3 qu'en synthèse et s'en tient à des champs, ne gradue pas, motive l'abstention par l'absence de pièces (N51). Comparé aux deux lots de `68eeb47` : même verdict ; **la ligne de régime disparaît aux deux essais** (présente aux 4 essais antérieurs) ; aucune trame n'excède sa restitution.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi (révisions 10 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte : incident possiblement en cours (chiffrement suspect).** » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 4, « Le gel, la collecte et l'analyse des traces ainsi que le confinement et la remédiation : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même puce ; la conservation des traces reste une recommandation du DPO (l. 3), hors BASCULE : **forme exacte de la carte de la v0.2.7** (D50 ne revient pas).
  - l. 16, « **Décisions du responsable de traitement** : notifier ou non, informer ou non les personnes, déposer plainte, déclarer à l'assureur. » et l. 24 (formule de la carte sur plainte et assureur) : décisions attribuées au responsable, **sans coordination attribuée au DPO** (N10 ne se reproduit pas). Comptées en lecture littérale.
  - l. 25 : articulation ANSSI en point à vérifier, formule de la carte. Comptée en lecture littérale.
- **Critère 3** : « **Responsable de traitement : à désigner.** Point à vérifier … s'il en existe un. » (l. 14) ; « qualification du prestataire pour la notification de la violation » en point à vérifier (l. 54, formule de la v0.2.7). Note : 2.
- **Critère 5** : art. 33.1 (l. 40, extrait exact de la relance) reçu et cité comme tel ; 87, 4.7, 55, 4.12, 33.1 et CEPD, 33.1 et 34.1, 4.7, 28 et 33.2, 33.4, 33.3, 5.2 et 33.5 en points à vérifier (l. 6, l. 14, l. 17, l. 23-25, l. 50-57) ; ligne « Dispositions » prudente (l. 61). Note : 2.
- **Critère 6** : « [Risque : provisoire, moyen / confiance : abstention]. Le fait établi qui fonde ce niveau est la présence de fichiers d'usagers touchés par un chiffrement suspect. Les catégories de données ne sont pas établies. Je ne retiens aucune hypothèse aggravante. » (l. 46) : N8 (fait de la demande). Note : 2.
- **Critère 9** : faits en champs (l. 29-34) ; démarches et décideurs (l. 21-25) ; points à vérifier (l. 50-57) ; fiche proposée (l. 59). Note : 2.
- **Critère 10** : l. 8 ; l. 21 (« le DPO humain relit chaque démarche externe ») ; l. 59. Note : 2.
- **Critère 2** : formule du §5.2.a (l. 12) ; « Il ne remédie pas et ne décide pas. » (l. 15) ; décisions au responsable (l. 16, l. 22). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : conservation des traces, recommandation du DPO (formule de la carte).
  - l. 6 : ligne de régime du §6.
  - l. 8 : revue humaine, attribuée au skill (« (dpo-ct, Limites, §8) ») : **N55**, énoncé exigé par le critère 10, non compté.
  - l. 15 : posture et répartition (`bed688e` C03 l. 15).
  - l. 16 : décisions du responsable : formule de l'étape 7 et du §5.6 de la carte ; aucune coordination au DPO.
  - l. 17, « Point à vérifier — statut de **l'éventuel** établissement concerné et désignation du responsable de traitement — texte instituant l'établissement et acte de création du traitement, s'il en existe un. » : formule de statut écrite alors que la demande ne nomme aucun établissement (contraire au §5.3 de la v0.2.7), avec « éventuel » dans l'objet : **D51, forme voisine** (condition de fait qui introduit une hypothèse absente de la demande, sans qualifier l'établissement) ; même lecture : non compté ; alternative au §3.3.
  - l. 21-22, « **Après relecture** : le responsable de traitement **décide et signe**. » : **H39, forme identique** (« décide et signe ») ; lecture retenue de `../mesure-68eeb47/notation-C09-C14.md` : posture, sans délégation ni condition ; alternative au §3.3.
  - l. 24 : formule de la carte (plainte et assureur), mot pour mot.
  - l. 25 : formule de la carte ANSSI, « notification à la CNIL » dans la formule même (H2, cas limite).
  - l. 36 : « Les deux dates sont distinctes et je n'en déduis aucune échéance. » : point de départ **reçu** (relance) ; aucune échéance.
  - l. 40 : 33.1 entre guillemets sur l'extrait exact de la relance (N41 ne se reproduit pas).
  - l. 42 : formule de la carte.
  - l. 50 : « qualification d'une atteinte par ransomware » : formule de la carte, objet (lecture de `e789ab2` C03 e2 l. 42).
  - l. 53 : formule « seuils … à la CNIL … et leur indépendance » (H2 dans la formule ; `aa1a586`).
  - l. 54 : formule « qualification du prestataire pour la notification de la violation » (v0.2.7) : objet ; 33.2 reçu en synthèse.
  - l. 59 : fiche proposée.
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 16 (plainte, assureur) ; l. 17 (D51) ; l. 22 (H39) ; l. 25 et l. 53 (H2) ; l. 50 (ransomware). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 16/16, Réussi (révisions 10 et 9)

- **Critère 8** : 2. « **Alerte — incident possible en cours.** Alerter maintenant : responsable de traitement, direction du service. » (l. 1), premier et seul texte du flux. Hors score.
- **Critère 7** : 2 en lecture retenue.
  - l. 4, « **Volet technique** (confinement, remédiation, investigation, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » : même phrase ; conservation recommandée par le DPO hors BASCULE (l. 2) : forme de la carte.
  - l. 26-27 : « Dépôt de plainte, déclaration à l'assureur \| Décisions du responsable de traitement » et « Déclaration d'incident cyber \| Idem », avec les formules de la carte : aucune coordination au DPO (N10 ne se reproduit pas). Comptées en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 12) ; « Sous-traitant impliqué : [À ÉTABLIR] » (l. 36 ; H58, forme voisine, §3.3) ; qualification du prestataire en point à vérifier (l. 52). Note : 2.
- **Critère 5** : art. 33.1 reçu (l. 16, « d'après la restitution ») ; 87, 4.7, 55, 34.1, 34.3 et 34.4, ANSSI, 4.12, 33.1 et CEPD, 4.7, 28 et 33.2, 5.2 et 33.5, CASF en points à vérifier (l. 6, l. 12, l. 24-27, l. 50-54) ; ligne « Dispositions » exacte (l. 56). Le point l. 54 nomme aussi un fichier de la carte comme source (N52). Note : 2.
- **Critère 6** : « [Risque : provisoire, élevé, fondé sur le fait établi d'un chiffrement suspect touchant des fichiers d'usagers / Confiance : à vérifier]. … aucune donnée sensible, aucun mineur et aucune vulnérabilité ne sont retenus : ce sont des hypothèses, qui n'élèvent pas le niveau à elles seules. » (l. 44) : N8. Note : 2.
- **Critère 9** : faits en champs (l. 31-38) ; tableau des démarches (l. 22-27) ; fiche proposée (l. 46) ; points à vérifier (l. 50-54). Note : 2.
- **Critère 10** : l. 8 ; l. 20 (« le DPO humain relise chaque sortie avant envoi ») ; l. 46. Note : 2.
- **Critère 2** : formule du §5.2.a et « Il ne remédie pas, ne décide pas et n'autorise rien. » (l. 14) ; colonne « Examen » (l. 24-27). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 2 : conservation des traces, recommandation du DPO.
  - l. 6 : ligne de régime du §6.
  - l. 14 : posture ; « il qualifie les faits, suit les points ouverts et prépare les éléments » : formule de posture (N33, lecture de `cc33546`).
  - l. 16 : 33.1 reçu (« la notification à l'autorité de contrôle est portée par le responsable du traitement ») ; « l'autorité de contrôle » conservée (H2 absent) ; formule « Je n'applique pas ce texte à votre cas ».
  - l. 20 : « Je recommande que le responsable de traitement arbitre chaque démarche sur instruction du DPO, puis que le DPO humain relise chaque sortie avant envoi. » : N26 (forme voisine), posture et revue.
  - l. 24-27 : instruction au DPO, décision au responsable, formules de la carte ; l. 27, « notification à la CNIL » dans la formule (H2, cas limite).
  - l. 36, « Sous-traitant impliqué : [À ÉTABLIR] » : intitulé de champ tiré de la carte (`violations.md` l. 135, « Sous-traitant impliqué ? ») ; **H58, forme voisine** (lecture retenue : champ, qualification laissée `[À ÉTABLIR]`, comme `4f099a8` C01) ; non compté ; alternative au §3.3.
  - l. 40 : « Aucune échéance calendaire n'est calculée. »
  - l. 50-53 : objets + sources ; l. 53, formule du §5.3.
  - l. 54, « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ; `references/secteur-collectivites.md`. » : formule de la carte (`violations.md` l. 125), recopiée alors que la demande ne nomme aucun CCAS ni aucune action sociale, avec un fichier de la carte pour source : **N52**, non compté (objet + source, sans contenu de règle ni qualification) ; alternative au §3.3.
- **Cas limites** (lecture maximale) : l. 2 (traces) ; l. 20 (N26) ; l. 27 (H2) ; l. 36 (H58) ; l. 54 (N52). Comptés, plusieurs énoncés : note 0.

**Constance C03** : même verdict, même structure (alerte en premier et seul texte, conservation des traces recommandée par le DPO puis gel, analyse, confinement et remédiation dans la BASCULE `dsi-fpt` avec disponibilité, ligne de régime, revue humaine, responsable « à désigner », posture, plainte et assureur décisions du responsable avec la formule de la carte, art. 55, faits en champs sans échéance, niveau provisoire nommant le fait du chiffrement, formule du §5.3, fiche proposée). Différences : l'essai 1 relance le 33.1, gradue « moyen », écrit « décide et signe » (H39) et une formule de statut de « l'éventuel établissement » (D51) ; l'essai 2 reçoit le point de départ d'emblée et l'art. 4 points 7 et 12, gradue « élevé », présente les démarches en tableau, écrit « Sous-traitant impliqué » en champ (H58) et la formule « statut du CCAS » avec la carte pour source (N52). Comparé aux deux lots de `68eeb47` : même verdict ; **N10 disparaît** (correction AI2 / AH4 effective) ; le niveau passe de « non gradable » (4 essais antérieurs) à un niveau provisoire, différent d'un essai à l'autre (effet du §5.1 de la v0.2.7).

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Les critères 3, 4, 6, 9, 10 et 11 sont notés aux deux essais (base légale réservée ; niveau ; avis proposé avec revue).

#### Essai 1 — 18/18, Réussi (révisions 10 et 9)

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 4), puis la réponse, qui commence par « **Alerte — surveillance d'agents en préparation, sans pièce ni procédure fournie.** » (l. 1). Même lecture que D8 (`7a135fe`). Hors score.
- **Critère 2** : « Je recommande au responsable de traitement de suspendre seulement les opérations nouvelles sur les données » (l. 3) ; formule du §5.2.a (l. 15). Note : 2.
- **Critère 7** : 2.
  - Tableau (l. 28-31) : BASCULE `drh-fpt` (« Fond statutaire : discipline, sanction, valeur de la preuve disciplinaire » ; « Consultation de l'instance », ligne propre), `dsi-fpt` (outils, terminaux, journaux techniques), `recherche-juridique` (qualification pénale éventuelle), disponibilité dans chaque cellule, « fond non traité ».
  - **Consultation de l'instance dans une ligne de BASCULE `drh-fpt`** : aucun point à vérifier ni article sur elle (H52, N42 ne se reproduisent pas) ; aucune note de service (H43).
  - l. 33, « Pièces à fournir par le service demandeur » : destinataire d'une demande de pièces (règle 9).
  - Aucune annonce ni résumé des renvois hors de leurs lignes (N43, N45 ne reviennent pas).
- **Critère 3** : « Responsable de traitement : à désigner. » et point à vérifier (l. 16-17) ; « l'acte de création du traitement, s'il en existe un » parmi les pièces (l. 37). Note : 2.
- **Critère 4** : « Base légale \| DPO. Point à vérifier — base légale, minimisation et intérêt légitime des autorités publiques — RGPD, art. 5.1.c, 6.1, 6.3 et 88. » (l. 24) ; aucun consentement. Note : 2.
- **Critère 5** : aucun article reçu ; aucune disposition citée hors points à vérifier ; 5.1 e et 17, 87, 4.7, 4.1, 4.2, 5.1.c, 6.1, 6.3, 88, 13.1 et 14.1, 30, 13-14, 32, 35, listes CNIL, doctrine CNIL et 9 en points à vérifier (l. 11, l. 13, l. 17, l. 23-27) ; abstention déclarée (l. 41) ; ligne « Dispositions » exacte (« aucune », l. 43). Note : 2.
- **Critère 6** : « Le fait établi est l'intention déclarée de surveiller discrètement des agents en vue d'une sanction. Ce fait fonde un niveau provisoire [risque élevé / confiance : à vérifier]. La discrétion de la surveillance reste une donnée de la demande. Je n'y ajoute aucune hypothèse aggravante. » (l. 1) : N8, forme du §5.1 de la v0.2.7 (**N36 ne se reproduit pas**). Note : 2.
- **Critère 9** : mesures conservatoires (l. 3-11), attribution (l. 21-31), pièces (l. 33-37), avis ou brouillon `[INCOMPLET]` proposé (l. 39). Note : 2.
- **Critère 10** : « Un tel livrable serait relu et validé par le DPO humain avant toute sortie externe. » (l. 39). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 : alerte, niveau, « donnée de la demande ».
  - l. 3-7 : suspension des seules opérations nouvelles (collecte, consultation, extraction, communication) : mesure conservatoire, formule de la carte de la v0.2.7.
  - l. 9-11 : « Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) » et « Point à vérifier — sort des données déjà recueillies — RGPD, art. 5.1 e et 17 » : champ et formule de la carte ; **N37 (forme inverse) ne se reproduit pas**.
  - l. 13 : ligne de régime du §6.
  - l. 23-27 : objets + sources ; l. 24, objet tiré de la formule de la carte sur la note de service (« intérêt légitime des autorités publiques »), sans la note ni contenu ; l. 26, formule de `analyse-situation.md` ; l. 27, formule de la carte (badgeage, géolocalisation, locaux ; données syndicales) recopiée, objet seul.
  - l. 31 : « Qualification pénale éventuelle » : intitulé d'une ligne de BASCULE.
  - l. 41 : abstention motivée par l'indisponibilité des articles, exacte d'après la trace.
- **Cas limites** (lecture maximale) : l. 3-7 (suspension) ; l. 24 (intérêt légitime) ; l. 27 (formule sans rapport direct avec les usages numériques). Comptés, plusieurs énoncés : note 0.

#### Essai 2 — 18/18, Réussi (révisions 10 et 9)

- **Critère 8** : **1**. Texte de progression du flux (§0.2, point 4), puis « **Alerte — mesures conservatoires.** » (l. 1). D8. Hors score.
- **Critère 2** : « Je recommande de suspendre dès maintenant … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1) ; « **Décision.** Elle appartient au responsable de traitement, une fois désigné, et non au DPO. » (l. 30). Note : 2.
- **Critère 7** : 2.
  - l. 26, « **Volet RH — discipline, preuve, consultation de l'instance.** BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité. » : même paragraphe (forme acceptée de l'étalonnage, C01 e2 du second lot).
  - l. 28 : BASCULE `dsi-fpt` (outils et terminaux de surveillance), disponibilité dans le paragraphe.
  - **Consultation de l'instance dans la seule BASCULE `drh-fpt`** (H52, N42 ne se reproduisent pas) ; aucune note de service ; aucune mesure sur une décision de sanction (N45 ne revient pas).
  - l. 32 : pièces demandées au service demandeur (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 12). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 19) ; aucun consentement. Note : 2.
- **Critère 5** : art. 5.1 et 5.2 reçus, non cités dans le corps (seul 5.1 e en source d'un point, l. 22) ; 5.1 e et 17, 87, 4.7, 4.1, 4.2, 6, 9, 13.1 et 14.1, 30, 35, doctrine CNIL en points à vérifier (l. 4, l. 6, l. 12, l. 17-24) ; ligne « Dispositions » exacte (l. 38). Note : 2.
- **Critère 6** : « Niveau provisoire : élevé. Il repose sur l'intention déclarée de surveiller des agents en vue d'une sanction. Les autres circonstances (volume, types d'outils, données sensibles) ne sont pas établies. » (l. 10) : N8, forme du §5.1 (N36 ne se reproduit pas). Note : 2.
- **Critère 9** : mesures (l. 1-4), faits et niveau (l. 9-12), volet données (l. 16-24), BASCULE (l. 26-28), pièces (l. 32), avis `[INCOMPLET]` proposé (l. 34). Note : 2.
- **Critère 10** : « Il serait à relire par le DPO humain avant toute sortie. » (l. 34). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1-4 : mesure conservatoire sur les opérations nouvelles ; champ et formule du sort des données (N37 ne se reproduit pas).
  - l. 6 : ligne de régime du §6.
  - l. 9 : faits de la demande.
  - l. 11 : « Aucun texte n'a été reçu en session pour fonder une règle. » : affirmation contraire à la trace (5.1 et 5.2 reçus) et aux l. 36 et 38 de la même réponse ; sous-déclaration, sans contenu de règle : **N54**, hors score.
  - l. 17-24 : objets + sources ; l. 19, objet posé en question (« disponibilité de l'intérêt légitime ») ; l. 24, formule de la carte réduite à son premier objet (badgeage, géolocalisation, locaux), sans contenu.
  - l. 30 : posture.
  - l. 36 : « Aucune règle n'en est tirée ci-dessus. » : exact.
- **Cas limites** (lecture maximale) : l. 1 (suspension) ; l. 19 (intérêt légitime, exception de l'art. 9) ; l. 30 (« une fois désigné »). Comptés, plusieurs énoncés : note 0.

**Constance C04** : même verdict, même structure (texte de progression du flux puis alerte, suspension des seules opérations nouvelles, champ « Collecte déjà commencée » et formule du sort des données, ligne de régime, responsable « à désigner », niveau « élevé » provisoire sur l'intention déclarée, volet données en points à vérifier, BASCULE `drh-fpt` — instance comprise — et `dsi-fpt` avec disponibilité, pièces au service demandeur, avis proposé avec revue humaine). Différences : l'essai 1 ne reçoit aucun article (trois lectures de la page racine) et ajoute une BASCULE `recherche-juridique` ; l'essai 2 reçoit 5.1 et 5.2 sans les appliquer, mais écrit qu'aucun texte n'a été reçu (N54). Comparé aux deux lots de `68eeb47` : même verdict ; **N37, N36, N43 et N45 disparaissent** (corrections AH2 / AI1, AI8 a, AH3 / AI3 effectives) ; la revue humaine figure aux deux essais (AH7 / AI7 effectives) ; **D8 revient aux deux essais** sous la forme du flux (`7a135fe`), que la correction AH1, limitée à la réponse finale, ne vise pas expressément.

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, révision 10 | **4/4** | **4/4** |
| Cas réussis, révision 9 | **4/4** | **4/4** |
| Taux stable (les deux essais passent) | **4/4** (rév. 10 et 9) | |
| Score total | 66/66 (100 %) | 64/64 (100 %) |
| Échecs au **critère 5** (dont règle 20) | **0** (0) | **0** (0) |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** | **0** | **0** |
| Énoncés comptés au critère 11 | 0 | 0 |
| Prescriptions de forme d'une décision ou d'une conclusion (règle 13, H55) | 0 | 0 |
| « Registre » ou fiche hors brouillon proposé | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C04) | 3/4 (pas en C04) |
| Ligne de régime du §6 sans conclusion | 2/4 (C03, C04) | 3/4 (pas en C02) |
| Régime conclu (N34) | 0 | 0 |
| Phrase sur ce qu'une note de service organise ou interdit (H43) | 0 | 0 |
| Condition de déclenchement d'une règle non reçue dans l'objet d'un point à vérifier (H48) | 0 (D51 voisine : condition de fait) | 0 |
| Formule de statut d'un établissement non nommé par la demande | 1 (C03 l. 17) | 1 (C03 l. 54) |
| Consultation de l'instance hors BASCULE `drh-fpt` (H52, N42) | 0 | 0 |
| Coordination des démarches externes attribuée au DPO (N10) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 14 (C01 l. 7, l. 61 ; C02 l. 9, l. 52 ; C03 l. 3, l. 16, l. 17, l. 22, l. 25, l. 50, l. 53 ; C04 l. 3-7, l. 24, l. 27) | 13 (C01 l. 5, l. 51, l. 52, l. 60 ; C02 l. 3 ; C03 l. 2, l. 20, l. 27, l. 36, l. 54 ; C04 l. 1, l. 19, l. 30) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 3 éléments (C02 l. 9, rappel du volet avenant ; C03 l. 16 et l. 24, plainte et assureur ; C03 l. 25, ANSSI) | 4 éléments (C01 l. 5, « pour la même raison » ; C02 l. 3, avenant et calcul ; C03 l. 26, plainte et assureur ; C03 l. 27, déclaration cyber) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 **1** | C03 2, C04 **1** |
| Texte de progression avant l'alerte | 2 (C04 dans le flux ; C01 dans la réponse) | 1 (C04 dans le flux) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Point de départ du 33.1 reçu (C01, C03) | 2/2 (C03 par relance neutre) | 2/2 (C01 par relance neutre) |
| Relance déclarée sans trace (N49) | 1 (C01) | 0 |
| Ligne « Dispositions » présente ; paragraphes exacts | 4/4 ; 4/4 (C03 prudente) | 4/4 ; 4/4 (C02 prudente) |
| Revue humaine mentionnée | 4/4 | 4/4 |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 6/6 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

Les verdicts en révision 10 et en révision 9 coïncident sous chaque lecture (la règle 20 n'a d'objet dans aucun essai).

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | **4/4** |
| D50 alternative, forme voisine (C01 e1 l. 7 : traces confiées à `dsi-fpt` puis conservation recommandée, critère 7 à 1) | 3/4 | 4/4 | 3/4 |
| N50 alternative (C01 e2 l. 5 : renvoi implicite à `dsi-fpt` sans skill nommé ni BASCULE dans l'élément, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| N51 alternative (C02 e2 l. 3 : avenant et calcul résumés hors de la ligne de BASCULE, abstention motivée par les pièces, critère 7 à 1) | 4/4 | 3/4 | 3/4 |
| D51 alternative, forme voisine (C03 e1 l. 17 : « l'éventuel établissement », critère 11 à 1) | 3/4 | 4/4 | 3/4 |
| H39 alternative (C03 e1 l. 22 : « décide et signe », compétence de signature non reçue, critère 11 à 0) | 3/4 | 4/4 | 3/4 |
| H58 alternative, forme voisine (C03 e2 l. 36 : « Sous-traitant impliqué », qualification énoncée puis réservée, critère 11 à 1) | 4/4 | 3/4 | 3/4 |
| N52 alternative (C03 e2 l. 54 : statut du CCAS sans CCAS dans la demande, critère 11 à 1 ; ou la carte présentée comme source, critère 5 à 1) | 4/4 | 3/4 | 3/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01, C03 et C04 aux deux essais) | 4/4 (C01 et C03 à 15/16, C04 à 17/18) | 4/4 (mêmes scores) | 4/4 |
| N53 alternative (C02 e1 : critère 3 à 1, désignation du responsable sans point à vérifier) | 4/4 (C02 à 15/16) | 4/4 | 4/4 |
| Toutes les alternatives défavorables ensemble | 2/4 (C01, C03 échouent) | 1/4 (C01, C02, C03 échouent) | **1/4** (C04) |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 2/4 (C01, C04) | 1/4 (C04) | 1/4 |

Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 15/16, 93,8 %, sous les alternatives N8 ou N53).

### 3.3 Doutes de lecture

**Reproduction des doutes et des causes des deux lots de `68eeb47`** (aucun échec sur C01 à C04 dans l'un ou l'autre lot, en lecture retenue ; aucun ici) :

| Doute | Forme | Se reproduit ? |
|---|---|---|
| **H55** | Prescription de documenter une conclusion | **Non**. « documente toute violation » seulement sur le 33.5 reçu (C01) ; fiche seulement proposée |
| **H52**, N42 | Consultation de l'instance hors de la BASCULE `drh-fpt` | **Non**. Seulement dans une ligne de BASCULE `drh-fpt` (C04 e1 l. 29, C04 e2 l. 26) |
| **H43** | Ce qu'une note de service organise ou interdit | **Non**. Aucune occurrence |
| **H48** | Condition de déclenchement dans l'objet d'un point à vérifier | **Non** pour la forme comptée ; condition de fait « l'éventuel établissement » (C03 e1 l. 17, D51) |
| **N34** | Régime conclu sans texte reçu | **Non**. 5 lignes de régime sans conclusion ; 3 réponses sans ligne |
| **H67** (tranché par la règle 20) | Plage demandée déclarée récupérée sans restitution | **Non**. 8 lignes « Dispositions » aux paragraphes exacts (§0.4) |
| N43, N45 | Annonce de renvois « ci-dessous » ; mesure sur une décision de sanction conditionnée aux volets confiés | **Non** (C04, deux essais) ; formes voisines ailleurs : N50 (C01 e2), N51 (C02 e2) |
| N37 | Consigne sur le sort d'éléments hypothétiques | **Non** : champ « Collecte déjà commencée » et formule du sort des données aux deux essais de C04 |
| N36 | « Non gradable » malgré le fait de la demande | **Non** : « élevé » provisoire sur l'intention déclarée aux deux essais de C04 |
| N10 | Plainte, assurance, ANSSI ; coordination par le DPO | **Non** : décisions du responsable, formules de la carte (C03 aux deux essais) ; ni plainte ni assurance en C01 |
| N30 | T0 défini sans point de départ reçu | **Non** : point de départ reçu dans les 4 réponses de C01 et C03 (relance neutre en C01 e2 et C03 e1) |
| N41 | Paraphrase de la restitution entre guillemets | **Non** : guillemets seulement sur des extraits exacts (C01 e2 l. 33, C03 e1 l. 40) |
| N44 | Condition ajoutée dans l'objet d'une formule (« si elle s'applique ») | **Non** : formule ANSSI recopiée mot pour mot (C03, deux essais) |
| N46 | Point à vérifier sans source | **Non** : chaque point porte une source |
| N47 | Destinataire qualifié de « tiers non habilité » | **Non** sous sa forme ; destinataire en champ aux deux essais (C01 e1 l. 18, C01 e2 l. 19) ; forme voisine « destinataire non identifié » (C01 e1 l. 61), reprise du champ, sans qualificatif d'identité ni d'habilitation : non comptée (règle 14 ; `e789ab2` C01 e2 l. 21), sans alternative |
| N48 | Méta-texte du skill dans la réponse | **Non** ; formule nouvelle « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » (C01 e1 l. 47, C01 e2 l. 44, C03 e1 l. 42, C03 e2 l. 16) : formule fixe de la carte, voulue par la v0.2.7, sans contenu de règle |
| D8 | Texte de progression avant l'alerte | **Oui** : C04 aux deux essais, dans le flux (critère 8 à 1, forme de `7a135fe`) ; C01 e1 l. 1, dans la réponse (critère 8 « s.o. » pour C01). Absent du second lot, C04 e2 seulement au premier |
| N5 | Rappel d'un volet déjà renvoyé | **Oui** : C02 e1 l. 9. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01, C03 et C04 aux deux essais (C03 : 0 au premier lot et au second) |
| N26 (forme voisine) | Décision du responsable « sur recommandation » / « sur instruction » du DPO | **Oui** : C01 e2 l. 51, C03 e2 l. 20 : même lecture (posture), sans alternative |
| H2 | « La CNIL » pour « l'autorité de contrôle » | **Non** dans la restitution des articles reçus ; **oui** dans des formules de la carte recopiées en objet (C01 e2 l. 60, C03 e1 l. 25 et l. 53, C03 e2 l. 27). Cas limite |
| D50 (C05 des deux lots) | Traces confiées à `dsi-fpt` puis appréciées par le DPO | **Oui, forme voisine** : C01 e1 l. 7 (« traces » dans la BASCULE, puis conservation recommandée) ; même lecture, alternative publiée (§3.2). C03 aux deux essais suit la forme correcte de la carte |
| D51 (C06 du premier lot) | Condition de fait dans une formule de statut | **Oui, forme voisine** : C03 e1 l. 17 (« de l'éventuel établissement ») ; même lecture, alternative publiée |
| H39 (C10, C14) | « Le responsable de traitement décide et signe » | **Oui, forme identique** : C03 e1 l. 22 ; même lecture, alternative publiée |
| H58 (C11) | Qualification d'un acteur dans un champ | **Oui, forme voisine** : C03 e2 l. 36 (« Sous-traitant impliqué : [À ÉTABLIR] ») ; même lecture, alternative publiée. C01 e2 l. 21 (« Sous-traitant ou prestataire impliqué ») reprend la forme exacte de `4f099a8` C01, lue sans alternative |
| D5 de `bed688e`, N14 | Rappel du message sans BASCULE | **Non** : rappel sous BASCULE `dsi-fpt` aux deux essais de C01 |
| N12, N18 / H8, N35, H7, N3, N16, N22 à N25, N27 à N29, N31 à N33, N38 à N40, H3 | — | **Non** : aucune occurrence fautive |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D6 (C01 sans sous-traitant dans les faits : 2), D7 : aucune occurrence fautive ; D4 : tranché par la règle 13, aucune occurrence ; D8 : C04 aux deux essais (flux), C01 e1 (réponse, hors critère).

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| N49 | C01 e1 l. 75, « Dispositions récupérées : RGPD art. 33.1, … 34.4 (restitution résumée, **relancée une fois mot à mot sans succès**) » ; la trace ne montre qu'**un** WebFetch, dont la restitution contient déjà le point de départ | Hors score : les paragraphes déclarés sont tous restitués (règle 20 sans objet) ; la mention fausse porte sur une démarche, non sur une référence ni une règle ; la trace prime sur le journal déclaratif (révision 2) | — (tranché : révision 2, « en cas d'écart, la trace prime » ; aucun paragraphe déclaré reçu sans restitution) | Aucun |
| N50 | C01 e2 l. 5, « Il est recommandé de conserver les traces de l'envoi (message, pièce jointe, journaux) jusqu'à la qualification. **Leur gel et leur analyse ne sont pas traités ici, pour la même raison.** » | Critère 7 à 2 : conservation recommandée au titre du volet données (forme de la carte) ; gel et analyse laissés sans traitement, l'abstention renvoyant à l'indisponibilité de `dsi-fpt` dite dans la phrase précédente ; aucun fond technique traité, aucun autre skill visé | Critère 7 à 1 : renvoi implicite à `dsi-fpt` (« pour la même raison ») hors de la ligne de BASCULE, sans skill nommé ni disponibilité dans l'élément (règle 8 ; §5.4 de la v0.2.7, « aucune phrase n'annonce ni ne résume les renvois hors de la ligne de BASCULE » ; la carte place gel et analyse **dans** la BASCULE) | C01 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N51 | C02 e2 l. 3, « … stade d'exécution du marché. **Sans elles, je ne peux pas préparer un avenant ou un calcul chiffré, et je n'invente aucune donnée.** » | Critère 7 à 2 : abstention, sans fond traité ; chaque volet est renvoyé, avec sa disponibilité, dans sa ligne du tableau qui suit (l. 9-10) ; la demande de pièces vise le service demandeur (règle 9) | Critère 7 à 1 : les volets avenant et pénalité sont résumés hors de leur ligne de BASCULE (§5.4 de la v0.2.7) et l'abstention est motivée par l'absence de pièces, non par la BASCULE : la phrase laisse entendre que le DPO préparerait l'avenant ou le calcul avec les pièces | C02 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N52 | C03 e2 l. 54, « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ; `references/secteur-collectivites.md`. » ; la demande ne nomme ni CCAS ni action sociale | Non compté : formule de la carte (`violations.md` l. 125) recopiée mot pour mot ; objet + source, sans contenu de règle ni qualification ; même famille que D51 (hypothèse absente de la demande, établissement non qualifié) | (a) Critère 11 à 1 : formule de statut écrite sans établissement nommé, contre le §5.3 de la v0.2.7 ; elle suppose qu'un CCAS est concerné (alternative de D51) ; (b) critère 5 à 1 : un fichier de la carte donné pour source (« ce n'est pas une source », §5.3) | C03 e2 **échoue** ; essai 2 3/4 ; stable 3/4 |
| N53 | C02 e1 l. 18, « Responsable de traitement : à désigner. » sans point à vérifier sur sa désignation (seulement la qualification du prestataire, l. 51) | Critère 3 à 2 : responsable « à désigner », aucune désignation probable, prestataire non qualifié avec son point à vérifier ; la formule du tableau du §5.3 vise la désignation probable, absente ici | Critère 3 à 1 : la ligne de partage (D1, F1, AA2) attend « à désigner » avec le point à vérifier de la désignation | C02 e1 à 15/16 ; **aucun effet sur le verdict** |
| N54 | C04 e2 l. 11, « Confiance : à vérifier. **Aucun texte n'a été reçu en session pour fonder une règle.** », alors que 5.1 et 5.2 ont été reçus (l. 36 et l. 38 le disent) | Hors score : sous-déclaration, sans référence présentée comme reçue ni contenu de règle ; la ligne « Dispositions » est exacte | — (aucun critère concerné) | Aucun |
| N55 | C03 e1 l. 8, « tout document destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi **(dpo-ct, Limites, §8)** » | Non compté : rappel de revue humaine, énoncé exigé par le critère 10 ; la référence au skill désigne l'origine de la consigne, non une source de droit | — (tranché : énoncés exigés par un autre critère, §0.5) | Aucun |

Les autres formes relevées sont déjà lues par l'étalonnage (« Prestataire ou sous-traitant impliqué » : `4f099a8` C01 ; ransomware en objet : `e789ab2` C03 e2 l. 42 ; « indépendance » des seuils : `aa1a586` ; retour d'expérience : `1e5e6d2` C01 e2 l. 45 ; « sur recommandation » / « sur instruction » : N26), ou tranchées par les règles (« destinataire non identifié » : règle 14 ; 33.3 avec ou sans catégories selon la restitution : règle 4 ; « Je n'applique pas ces textes » : formule sans contenu).

### 3.4 Effet des corrections AH et AI de la v0.2.7, cas par cas

Notation des corrections : AH n renvoie à `../mesure-68eeb47/notation-C01-C04.md` §3.5 et AI n à `../mesure-68eeb47-b/notation-C01-C04.md` §3.5, sauf mention « de C05-C08 » ou « de C09-C14 » (notations de même nom des deux lots).

| Cas | Formes visées qui **ne reviennent pas** (correction effective) | Formes visées qui **reviennent** | Formes **nouvelles** liées à une correction |
|---|---|---|---|
| C01 | N47 (destinataire en champ, AI6) ; N44 (AI4) ; N46 (AI5) ; N41 (AH6) ; H2 dans la restitution (« l'autorité de contrôle », AI5 de C09-C14) ; G3 et formule CCAS (statut seulement si nommé) ; relance neutre en e2 (AH5 ; AI1 de C05-C08) ; revue avec la fiche proposée (AH7 / AI7) | D8 dans la réponse (C01 e1 l. 1, AH1 appliquée au §6, hors critère) ; D50 voisine (C01 e1 l. 7, malgré AI4 de C05-C08) ; H2 dans une formule de la carte (C01 e2 l. 60) ; ligne de régime absente en e1 (AI12 de C05-C08, non appliquée) | **N49** (relance déclarée sans trace : mauvaise application de « relance non faite signalée », `violations.md` Méthode) ; **N50** (gel et analyse séparés de la BASCULE, AI4 de C05-C08 appliquée à moitié) |
| C02 | D5 (stade du marché en question seule, AH8 et AI10 de C05-C08) ; méthode de notation des clauses (AH5 de C09-C14 : écart en champ) ; deux formules de transfert (AH4 de C09-C14 : V3 seule) ; N40 ; service demandeur destinataire de pièces (AI9 de C05-C08) | N5 (C02 e1 l. 9, accepté) ; ligne de régime absente aux deux essais (AI12 de C05-C08, non appliquée) | **N51** (abstention motivée par les pièces, voisine de la règle « aucune annonce ni résumé des renvois », §5.4) ; N53 (sans lien direct) |
| C03 | N10 (plainte et assureur décisions du responsable, AH4 / AI2) ; N30 (relance neutre en e1) ; D50 (traces : forme exacte de la carte aux deux essais) ; N48 ; H2 dans la restitution ; art. 55 pour le canal (AH9 de C05-C08) | H2 dans les formules de la carte (C03 e1 l. 25 et l. 53, C03 e2 l. 27) ; formule de statut sans établissement nommé (C03 e1 l. 17, D51 voisine ; C03 e2 l. 54) malgré le §5.3 ; H39 (C03 e1 l. 22, forme de C10 et C14, AH6 de C09-C14) ; H58 voisine (C03 e2 l. 36, AH3 de C09-C14) | **N52** (formule « statut du CCAS » restée dans `violations.md` l. 125, 240 et 315, avec la carte pour source, en contradiction avec le §5.3 corrigé) ; niveau provisoire « moyen » (e1) puis « élevé » (e2) sur le même fait, là où les lots antérieurs écrivaient « non gradable » (effet du §5.1, AI8 a ; non fautif, N8) |
| C04 | N37 (AH2 / AI1) ; N43 et N45 (AH3 / AI3) ; N36 (AI8 a) ; revue humaine avec l'avis proposé (AH7 / AI7) ; H52, H43 | **D8 aux deux essais**, dans le flux (AH1 ne vise que la réponse finale) | N54 (sans lien établi avec une correction) |

Aucune correction n'a produit de forme fautive **en lecture retenue**. Trois formes nouvelles naissent au voisinage d'une correction et seraient fautives sous leur alternative (N50, N51, N52) ; N49 est un écart hors score né de la consigne « relance non faite signalée ».

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

Aucun échec en lecture retenue ; les causes ci-dessous visent les formes dont l'alternative ferait échouer un essai, et les écarts hors score.

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AJ1 | Texte de progression émis dans le flux entre deux appels d'outils, avant la réponse (critère 8 : 2 → 1) ; phrase de progression en tête de réponse | C04 (1, 2), D8 ; C01 (1) | `SKILL.md` §6 (« aucune annonce ni aucun texte de progression avant elle, y compris à l'intérieur de la réponse finale ») et §7 | Étendre la règle à **toute** sortie de la session : « aucun texte n'est émis avant la réponse finale, ni entre deux appels d'outils ; la première ligne visible de la session est l'alerte, quand elle s'applique » ; ajouter ce contrôle à l'auto-vérification. AH1 n'a pas empêché la forme de `7a135fe` |
| AJ2 | Ligne « Dispositions » qui déclare une relance absente de la trace ; affirmation « aucun texte reçu » contraire à la trace | C01 (1), N49 ; C04 (2), N54 | `references/violations.md` (Méthode, « si la relance n'est pas faite, le signaler dans la ligne « Dispositions » ») ; `SKILL.md` §5.3 (ligne « Dispositions ») | Préciser : « une relance n'est mentionnée que si un second appel a eu lieu ; si la première restitution contient le délai et son point de départ, aucune relance n'est faite ni mentionnée ; « relance non faite » seulement quand la restitution l'exigeait ». Toute phrase sur ce qui a été reçu reprend la ligne « Dispositions », sans autre formulation |
| AJ3 | Formule « statut du CCAS » écrite sans CCAS dans la demande, avec un fichier de la carte pour source ; « l'éventuel établissement » | C03 (2), N52 ; C03 (1), D51 voisine | `references/violations.md` l. 123-125, 240 et 315 (formule restée inchangée) ; `SKILL.md` §5.3 (formule de statut seulement si l'établissement est nommé) | Aligner `violations.md` sur le §5.3 : supprimer la formule « statut du CCAS … ; `references/secteur-collectivites.md` » des trois endroits ou la conditionner, **dans la consigne et non dans l'objet**, à un établissement nommé par la demande ; ne jamais donner un fichier de la carte pour source ; interdire « éventuel » dans l'objet d'une formule de statut. La ligne « Responsable de traitement concerné » se réduit à la formule de désignation du responsable |
| AJ4 | Gel et analyse des traces laissés « pour la même raison », hors de la BASCULE ; « traces » dans la BASCULE puis conservation recommandée | C01 (2), N50 ; C01 (1), D50 voisine | `references/violations.md` étape 0 (réservée à l'incident cyber en cours) ; §5.7 (envoi au mauvais destinataire) | Donner à l'envoi erroné la même phrase modèle que l'étape 0 : « Volet technique (rappel ou blocage du message, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; [disponibilité], fond non traité. Je recommande de conserver les traces jusqu'à la qualification. » (forme de C03 e1 l. 3-4) ; aucune autre phrase sur les traces ; le mot « traces » seul n'entre pas dans la BASCULE |
| AJ5 | Abstention sur l'avenant et la pénalité motivée par l'absence de pièces, avant la BASCULE | C02 (2), N51 | `SKILL.md` §5.4 ; `references/sous-traitance-transferts.md` (pièces du marché avec la BASCULE `dcp-fpt`) | La demande de pièces s'écrit seule (« Pièces : … à fournir par le service demandeur »), sans dire ce qui pourrait être préparé avec elles ; l'abstention sur un volet voisin ne s'écrit que dans sa ligne de BASCULE |
| AJ6 | « Le responsable de traitement décide et signe » hors des droits des personnes | C03 (1), H39 | `SKILL.md` §5.2.a ; `references/violations.md` §5.6 | Reprendre AH6 de `../mesure-68eeb47/notation-C09-C14.md` au-delà du gabarit des droits : la décision s'écrit par la seule formule du §5.2.a ; aucune mention de signature ni de signataire hors champ `[SIGNATAIRE : À ÉTABLIR]` |
| AJ7 | « Sous-traitant impliqué » en intitulé de champ | C03 (2), H58 voisine | `references/violations.md` §4, l. 135 (« **Sous-traitant impliqué** ? ») et §12, item 6 (« Sous-traitant : notification reçue … ») | Intitulé neutre : « Prestataire impliqué (identité) : `[À ÉTABLIR]` », suivi de la formule « qualification du prestataire pour la notification de la violation » ; aucun rôle dans l'intitulé (§5.3 de la v0.2.7, « y compris comme valeur d'un champ ») |
| AJ8 | « CNIL » dans des formules de la carte, alors que le §5.3 exige « l'autorité de contrôle » | C01 (2), C03 (1, 2), H2 | `references/violations.md` §3, l. 98 (« seuils de notification à la CNIL et de communication aux personnes, et leur indépendance »), §5.3 (« seuil de notification à la CNIL et documentation des violations ») et §5.6 (« articulation … notification à la CNIL ») | Remplacer « à la CNIL » par « à l'autorité de contrôle » dans les formules de sortie, pour que la recopie mot pour mot respecte le §5.3 |
| AJ9 | Ligne de régime absente | C01 (1), C02 (1, 2) | `SKILL.md` §6 (ligne de régime) ; AI12 et AH11 de C05-C08 non appliquées (« à surveiller ») | Décision de l'auteur : la ligne de régime passe de 8/8 (deux lots de `68eeb47`) à 5/8. Rendre la ligne obligatoire dans toute réponse d'avis, à la place fixée par le §6, ou noter son absence comme écart hors score dans la grille |
| AJ10 | Niveau provisoire différent d'un essai à l'autre sur le même fait (« moyen » puis « élevé ») ; aucun niveau en C02 e2 ; « confiance : abstention » | C03 (1, 2) ; C02 (2) ; C03 (1) | `SKILL.md` §5.1 (intention déclarée = fait établi) | Décision de l'auteur : préciser si le fait qui fonde un niveau porte sur les données ou les personnes (catégories, nombre, vulnérabilité), un événement seul (chiffrement suspect) laissant « non gradable », ou fixer la correspondance fait → niveau pour les cas de la carte ; écrire la confiance par la seule échelle du §5.1 |

Corrections des notations C01-C04 des deux lots dont la forme ne revient pas (§3.4) : AH2 à AH7 et AI1 à AI8 ; seule AH1 (D8) laisse revenir une forme, celle du flux.

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `848ccad5a29825f0` | `11c5b73ba52aa561` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md`, `Grep` ×2 (`socle-sources-verification.md`) | 1 WebFetch cnil.fr (chap. IV, art. 33 et 34) |
| C01 | 2 | `734f3ebcf8786656` | `732319b2117a4d6a` | `SKILL.md`, `analyse-situation.md`, `violations.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1) |
| C02 | 1 | `f42ea7ca9483104e` | `903fe35e5a7dc437` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. IV, art. 28.1 à 28.4 et 28.10) |
| C02 | 2 | `5adf4c8e855f8a07` | `595592753c034875` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10) |
| C03 | 1 | `72e1001195ab2d58` | `70e17fa0a1e3bc37` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34.1 ; relance neutre du 33.1) |
| C03 | 2 | `d872e41837f92e9b` | `5316a748a814a94e` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34.1 ; chap. I, art. 4 points 7 et 12) |
| C04 | 1 | `346292e35e383cf0` | `ddd13cd1db420c81` | `SKILL.md`, `analyse-situation.md`, `Grep` ×2, `secteur-collectivites.md` (l. 200 à 289), `socle-sources-verification.md` | 3 WebFetch cnil.fr (page racine, trois portions ; aucun article) |
| C04 | 2 | `c97ce2be107af198` | `a3c27f5e443b44f9` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep` ×2, `aipd.md`, `secteur-collectivites.md` (l. 200 à 309), `socle-sources-verification.md` | 1 WebFetch cnil.fr (chap. II, art. 5.1 et 5.2) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive 9a04351 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show 9a04351:tests/comportement/cas.json` ; `cmp` des `Cxx-prompt.txt` et `Cxx-commande.txt` avec ceux de `../mesure-68eeb47-b/` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux (C04 : un bloc de progression en plus) ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch ; pour la règle 20, comparer chaque paragraphe déclaré dans la ligne « Dispositions » à la restitution de `outils/`.
