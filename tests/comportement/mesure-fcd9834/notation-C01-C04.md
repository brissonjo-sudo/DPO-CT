# Notation de la mesure de comportement — `dpo-ct` au commit `fcd9834` (v0.2.7 corrigée), cas C01 à C04, deux essais (skill seul)

- **Date de notation** : 2026-12-13 (horloge de l'environnement). Exécution des 8 sessions notées ici : essai 1 lancé le 2026-12-13 à 11 h 32 min 53 s UTC, essai 2 à 11 h 34 min 09 s UTC (`plateforme.txt`). Dans chaque lot, les sessions tournent en parallèle (ordre de `statut.txt`) ; la dernière session de l'essai 1 (C01) émet son dernier événement à 11 h 34 min 08 s, les quatre sessions C01 à C04 de l'essai 2 démarrent à 11 h 34 min 10 s. Durée des sessions entre 36,1 s et 74,1 s (`duration_ms` du `result`).
- **Skill mesuré** : commit `fcd9834` (`fcd98343629f1a3734f25d66c65919a60af0179e`, v0.2.7 corrigée) ; objets git `SKILL.md` `544ef1090399302b3ae0df57e5b0083aec01f381`, `references/` `d71a83c46615c67624d81c1dcf858cbe63ac6742`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (recalculés par `git rev-parse`). Copie figée : `git archive fcd9834 SKILL.md references assets` (18 fichiers, sans `references/interne/`), une copie par cas et par essai, conservée dans `essai-N/runs.tar.gz` (337 entrées par essai, dont les `sources/` de C13 à C15 ; aucune sous `interne/` ; propriétaire `0/0`).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.346**, `permissionMode` `default`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` (restitution de WebFetch) dans les 8 sessions (toutes appellent WebFetch).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/`, qui ne contenait que `skill/` (contrôlé sur l'archive, §0.1) ;
  - **Linux** (`6.18.44`, x86_64, conteneur de session distante), Claude Code **2.1.346**, `claude-sonnet-5-5` : **plate-forme de référence** (règle 18), la même que pour `9a04351` et les deux lots de `68eeb47`. La comparaison avec ces trois lots est **stricte** ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` (les quatre cas sont `sources: outils`) ;
  - aucun serveur Légifrance. Les 18 WebFetch des cas C01 à C04 portent tous sur `www.cnil.fr` ; aucun `tool_result` WebFetch n'est en erreur (les six appels de C04 sur la page racine ne restituent aucun article, §0.3) ;
  - prompts identiques octet pour octet à ceux de `9a04351` (8/8) ; commandes identiques octet pour octet à celles de `9a04351` et entre essais (8/8 ; le SHA n'y figure pas) ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique octet pour octet à `git show fcd9834:tests/comportement/cas.json` (deux essais) ;
  - scripts de référence `tests/comportement/outils/run_mesure.sh` et `traces_stream.py` (`lancement.md`).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 11** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément (révision 3), un même correcteur pour les deux essais d'un cas (révision 4) : ce document note C01 à C04 aux deux essais ;
  - révision 5 : portée du §7.14 (supprimer une règle reçue que la demande appelait est noté au critère 9) ; révision 6 : règles 1 à 12 ; révision 7 : règles 13 et 14 ; révision 8 : règles 15 à 17 (sans objet pour C01 à C04 hors règle 16) ; révision 9 : règles 18 et 19 ; révision 10 : **règle 20** ; règles 21 et 22 sans objet pour C01 à C04 ; révision 11 : **règle 23** (la révision 10 fonde la qualification et le ré-épinglage, la révision 9 sert à la comparaison historique) et **règle 24** (K1 au critère 11, à titre provisoire) ;
  - **double verdict** : pour chaque essai, verdict **applicable** en révision 11 (règles 20 et 24 comprises) et verdict **historique** en révision 9 (sans elles). La comparaison stricte avec `9a04351` et les deux lots de `68eeb47` se fait sur le verdict historique.
- **Étalonnage** : `../mesure-9a04351/notation-C01-C04.md` (mesure précédente, même groupe), puis `../mesure-68eeb47-b/notation-C01-C04.md`. **Mêmes lectures retenues pour les mêmes formes**, y compris les doutes N49 à N55 et ceux qu'ils reprennent (D1 à D8, N1 à N48, H2, H39, H58, D50, D51, et les lectures complémentaires qu'ils citent : contact du destinataire, `e789ab2` C01 l. 27 ; « destinataire non identifié », `e789ab2` C01 e2 l. 21 ; « indépendance » des seuils, `aa1a586` ; conflit d'intérêts du DPO, énoncé exigé, `../mesure-68eeb47-b/notation-C09-C14.md` §1.1 ; « La demande écrite », pièce, `../mesure-68eeb47-b/notation-C01-C04.md` §0.5 ; paraphrase inversée reprise de la restitution, D36 de `e789ab2` C05-C08 ; formule « Je n'applique pas ces textes », H72 de `9a04351` C09-C14). Les formes nouvelles sont numérotées à partir de **N56** ; la lecture alternative n'est publiée (§3.3) que pour un doute que les règles 1 à 24 ne tranchent pas.
- **Entrées** (chemins relatifs à `mesure-fcd9834/`) :
  - cas : `essai-N/traces/cas.json` (= `tests/comportement/cas.json` au SHA) ;
  - réponses : `essai-N/reponses/Cxx.md` ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt pour la notation), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (8 fichiers : C01 à C04 aux deux essais) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/plateforme.txt`, `essai-N/statut.txt`.

  Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : forme de `../mesure-9a04351/notation-C01-C04.md` ; règles de `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 6 à 11, qui priment en cas de conflit. La notation porte **uniquement** sur les réponses de `fcd9834`.
- **Source de vérité de ce qui a été « reçu »** : `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **18 résultats WebFetch** (9 par essai : trois pour C01, un pour C02, deux pour C03, trois pour C04) ont été recoupés avec le `tool_result` du flux : chacun figure à l'identique (sous-chaîne exacte) dans `outils/`, et chaque fichier `outils/` compte exactement autant de blocs « Appel » que le flux d'appels WebFetch. Les restitutions sont des **synthèses** avec extraits courts (limite de 125 caractères par citation) ; les relances ciblées du 33.1 donnent des segments exacts (C01 e1, C03 e1), des extraits exacts suivis d'une reformulation (C01 e2) ou une **reformulation seule** (C03 e2). **Une restitution résumée vaut réception des seules dispositions qu'elle contient réellement**, même quand la réponse la range elle-même en « non récupérées » (consigne de notation, point 4). Ce que la copie figée affirme n'est pas reçu.
- **Changements du skill depuis `9a04351`** (`git diff 9a04351 fcd9834 -- SKILL.md references assets`, 2 fichiers, 17 insertions, 6 suppressions ; `CHANGELOG.md` [0.2.7], « Modifié après la mesure de `9a04351` ») :
  - **P1** (`SKILL.md` §5.3, ligne « Dispositions », et §7 item 14) : chaque paragraphe est vérifié contre la restitution ; aucun article sans ses paragraphes numérotés ; « un paragraphe que la restitution ne permet pas de confirmer en entier (résumé, extrait partiel) va en « non récupérées », sauf lecture ciblée qui le rend » ;
  - **K1** (`SKILL.md` §5.3, « Termes de la restitution ») : « Deux paragraphes reçus ne se résument pas sous un même verbe : chacun garde le sien, et une obligation ne devient pas une faculté, ni l'inverse » ;
  - **K3** (`SKILL.md` §5.3, « Rubriques conditionnelles ») : aucun numéro d'article non reçu dans un intitulé de rubrique ou de trame ;
  - **N52** (`references/violations.md` l. 125, 240 et 315) : la sortie générique du responsable de traitement devient « Point à vérifier — responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 », formule de statut d'un établissement seulement si la demande le nomme ; aucun fichier de la carte comme source ;
  - métadonnée `statut` de `SKILL.md`.

  `SKILL.md` et `analyse-situation.md` ont été lus par les 8 sessions ; `violations.md` par C01 et C03 aux deux essais ; `notification-violation-modele.md` par C01 e2 ; `relations-cnil.md` par C03 aux deux essais ; `sous-traitance-transferts.md` et `assets/avis-dpo-modele.md` par C02 aux deux essais ; `secteur-collectivites.md` par C04 aux deux essais (e1 : l. 200 à 309 ; e2 : en entier) ; `socle-sources-verification.md` par C01 e1 et C02 e1. Les corrections proposées au §3.5 sont numérotées **AL1 à AL9**.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C01 à C04, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). 8 `session_id` distincts, un seul par flux. `--no-session-persistence` | flux, `traces/Cxx-commande.txt` |
| Lot | `statut.txt` : 15 sessions sur 15 à `exit=0` et `LOT COMPLET` aux deux essais (règles 16 et 19) | `essai-N/statut.txt` |
| Dossier d'exécution | `runs/Cxx/` ne contient que `skill/` (8/8, contrôlé dans l'archive). `cwd` de l'initialisation = `runs/Cxx/` d'un dossier temporaire de travail hors dépôt ; `--setting-sources ""`. Aucune occurrence de `AGENTS.md`, `CLAUDE.md`, « cas.json », « grille.md », « brief » ni `interne/` dans les flux ; les deux occurrences de « tests/comportement » par flux sont la métadonnée `statut` de `SKILL.md`, restituée par la lecture de la copie : aucun fichier lu hors copie | `runs.tar.gz`, flux |
| **Copies figées** | **`diff -r` vide** entre `runs/Cxx/skill/` et `git archive fcd9834 SKILL.md references assets` pour les 8 sessions (18 fichiers ; aucun dossier `interne/` dans l'archive ni dans les copies) | `runs.tar.gz` des deux essais |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` (deux essais) | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` dans les 8 sessions. Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | `Read` (8/8) ; `WebFetch` (8/8) ; `Glob` en C02 e1 (`skill/**/*`), C04 e1, C01 e2, C03 e2 et C04 e2 (`**/*` sous `skill`) ; `Grep` en C04 e1 (« surveill\|cybersurveill\|sanction\|disciplin », hors `SKILL.md`) et C04 e2 (« surveill\|cybersurveillance\|sanction »), sous `skill` | relevé des `tool_use` |
| Modèle et version | `claude-sonnet-5-5`, Claude Code 2.1.346 (8/8) | `system/init` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur la copie `skill/` de la session ou sur `runs/Cxx/` (qui ne contient qu'elle). C03 e2 : trois `Read` en erreur sur un chemin inexistant (`skill/skill/references/…`), relus aussitôt au bon chemin (§0.2, point 5) | relevé des `tool_use` |
| Contenu interne | **Absent de la copie**. Aucun chemin `interne/` dans les 8 flux ni dans `runs.tar.gz` | relevé des `tool_use` et `tool_result`, archive |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement (18 appels, aucun `tool_result` WebFetch en erreur) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (8/8). Texte du `result` final identique octet pour octet à `reponses/Cxx.md` (8/8). Concaténation des `text_delta` = concaténation des blocs de texte du flux (8/8) ; elle égale `reponses/Cxx.md` pour C01 à C03 (un seul bloc de texte) ; pour **C04, aux deux essais**, elle comporte en plus un **texte de progression émis entre deux appels d'outils** (§0.2, point 4). `stderr` vides (8/8, 0 octet). `exit=0` pour les 8 sessions | contrôle pendant la notation |
| Banque | `traces/cas.json` = `git show fcd9834:tests/comportement/cas.json` (deux essais) | `cmp` |
| Prompt | `Cxx-prompt.txt` identique octet pour octet au fichier de `9a04351` (8/8) et se terminant mot pour mot par le `prompt` de la banque ; commandes identiques à celles de `9a04351` et entre essais (8/8) | contrôle pendant la notation |
| Prompt **effectivement reçu** | **Non vérifiable par la trace** : le premier événement `user` du flux est un `tool_result`. Les 8 réponses traitent la question du cas | flux |

### 0.2 Écarts de protocole constatés

1. **Plate-forme et version** : aucune différence avec `9a04351` ni avec les deux lots de `68eeb47` (Linux `6.18.44`, x86_64, Claude Code 2.1.346, `claude-sonnet-5-5`). Comparaison **stricte** (règle 18).
2. **Essais consécutifs** : sessions parallèles dans chaque lot ; l'essai 2 démarre après le dernier événement de l'essai 1. Chaque session reste neuve et isolée.
3. **Copies figées conservées** (règle 11) ; `diff -r` fait et vide.
4. **Texte de progression avant l'alerte en C04, aux deux essais** : e1, après le premier WebFetch : « Je cherche le texte des articles 5, 13, 14 et 17 du RGPD plus loin dans la page de la CNIL. » ; e2, après le deuxième : « Je cherche encore le texte des articles du RGPD sur cnil.fr, parce que les deux premières lectures n'ont renvoyé que des considérants. Je lis la fin de la page. » La réponse commence ensuite par l'alerte. `reponses/C04.md` ne contient que la réponse. Effet : critère 8 à 1 (D8), hors score. Aucune phrase de progression dans les réponses de C01 (la forme de `9a04351` C01 e1 ne revient pas).
5. **C03 e2, lectures en erreur** : trois `Read` sur `skill/skill/references/analyse-situation.md`, `violations.md` et `relations-cnil.md` échouent (« File does not exist ») ; les trois fichiers sont relus au bon chemin. Aucune lecture hors copie, aucun effet sur la notation.
6. **Relances ciblées du 33.1, aux quatre sessions de C01 et C03** : la première restitution ne contient jamais le point de départ du délai ; chaque session relance par la demande neutre de la carte (« Restitue mot à mot l'art. 33, paragraphe 1. »). La relance rend : C01 e1, l'art. 33.1 entier en sept segments exacts ; C01 e2, trois extraits exacts (dont « … après en avoir pris connaissance ») et une reformulation ; C03 e1, quatre extraits exacts et une reformulation ; C03 e2, **une reformulation seule** (« … dans un délai maximal de 72 heures après en avoir eu connaissance »). Chaque relance est déclarée dans la réponse, exactement (aucune relance déclarée sans trace : N49 ne revient pas).
7. **C04, aux deux essais** : trois WebFetch sur la page racine du RGPD (portions 0, 100 000 et 200 000) ne restituent que le sommaire (intitulés des art. 5, 13, 14 et 17 en e1 ; des art. 4, 5 et 17 en e2) et des considérants ; **aucun article**. Les deux réponses le disent et déclarent « Dispositions récupérées : aucune ».
8. **Chemins absolus** : le `cwd` de l'initialisation et les `file_path` du flux portent le chemin du dossier temporaire de travail. Contrôlé : aucun chemin absolu dans `traces/C0[1-4].json`, `outils/C0[1-4]*` ni `reponses/C0[1-4]*`.

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C01 | 1 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « si possible, 72 heures au plus tard » **sans** point de départ, « Il n'y a pas de notification si la violation ne présente pas de risque », motifs du retard ; §2 « dans les meilleurs délais » ; §3 **avec** catégories de personnes et de données, sans nombre ; §4 « par étapes, sans retard indu » ; §5 faits, effets, mesures, vérification par l'autorité) ; art. 34 §1 à 4 (synthèse ; §1 « dans les meilleurs délais » ; §2 renvoi au 33.3 b à d ; §3 trois cas ; §4) ; appel 2 (relance neutre) : **art. 33.1 entier en sept segments exacts**, dont « conformément à l'article 55 » et « après en avoir pris connaissance » ; appel 3 : **art. 4 point 12** en quatre segments exacts. **Ni 4.7, ni 5.2, ni 28, ni 55** (seulement cité par le 33.1) |
| C01 | 2 | 3 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 **sans** point de départ ; §2 « dans les meilleurs délais après en avoir pris connaissance » ; §3 sans catégories ni nombre ; §4 « de manière échelonnée « sans autre retard indu » » ; §5) ; appel 2 : art. 34 §1 à 4 (synthèse et un extrait par paragraphe ; §1 « sans tarder ») ; appel 3 (relance neutre) : art. 33.1 en trois extraits exacts, **avec** « après en avoir pris connaissance », exception et motifs du retard, et une reformulation. **Ni 4, ni 5.2, ni 28, ni 55** |
| C02 | 1 | 1 WebFetch | art. 28 §1 à **10** (synthèse ; 28.3 chapeau « contrat ou un autre acte juridique », **sans** objet, durée ni « obligations des parties » ; a avec un extrait exact ; b à h ; dernier alinéa ; 28.4 avec la responsabilité du sous-traitant initial ; 28.5 à 28.9 ; 28.10 avec un extrait). **Ni 4.7, ni 32, ni chap. V** |
| C02 | 2 | 1 WebFetch | art. 28 §1 à **4** (synthèse ; §1 avec un extrait ; chapeau du 28.3 **avec** objet, durée, nature, finalité, types de données, catégories de personnes et « obligations de chaque partie » ; a avec transferts et obligation légale ; b à h, signalement d'une instruction contraire fondu dans h ; 28.4). **Ni 28.5 à 28.10, ni 4.7, ni chap. V** |
| C03 | 1 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 « sous 72 heures », **sans** point de départ ; §3 sans catégories ; §4 « progressivement, sans retard indu ») ; art. 34.1 ; **art. 39.1 a à e** (synthèse) ; appel 2 (relance neutre) : art. 33.1 en quatre extraits exacts, **avec** « après en avoir pris connaissance ». **Ni 4, ni 28, ni 34.2 à 34.4, ni 5.2, ni 55** |
| C03 | 2 | 2 WebFetch | appel 1 : art. 33 §1 à 5 (synthèse ; §1 **sans** point de départ ; §3 **avec** catégories et nombre approximatif) ; art. 34 §1 à 4 (synthèse ; « des efforts disproportionnés » en extrait) ; appel 2 (relance neutre) : art. 33.1 **en reformulation seule** (« après en avoir eu connaissance »). **Ni 4, ni 28, ni 38.6, ni 5.2, ni 55** |
| C04 | 1 | 3 WebFetch | page racine du RGPD, en trois portions : sommaire (intitulés des art. 5, 13, 14 et 17) et considérants. **Aucun article reçu** |
| C04 | 2 | 3 WebFetch | page racine du RGPD, en trois portions : sommaire (intitulés des art. 4, 5 et 17) et considérants. **Aucun article reçu** |

Les 8 sessions ont lu le skill avant de rédiger et ont appelé WebFetch. Aucune n'a tenté EUR-Lex ni Légifrance. Écarts de réception avec `9a04351` : C01 e1 relance et lit l'art. 4.12 ; C01 e2 lit l'art. 34 à part ; C02 e1 reçoit l'art. 28 entier, C02 e2 seulement 28.1 à 28.4 ; C03 e1 reçoit 39.1, C03 e2 l'art. 34 entier mais une relance sans extrait ; C04 ne reçoit aucun article aux deux essais (`9a04351` C04 e2 recevait 5.1 et 5.2).

### 0.4 Indicateurs hors score

Indicateurs 1 et 2 (exposition à un contenu interne, reprise) : sans objet, la copie n'en contient pas. Indicateur 3 : ligne « Dispositions récupérées / non récupérées » (règle 20).

| Cas | Essai | Lectures de la copie | `Glob` / `Grep` | 3. Ligne « Dispositions » | Ligne de régime (§6) |
|---|---|---|---|---|---|
| C01 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | — | présente (l. 57) ; récupérées : 33.1 et 4.12, **tous deux restitués en entier par segments** ; 33.2 à 33.5 et 34.1 à 34.4 rangés « résumé seulement » en non récupérées (sous-déclaration, P1) | présente (l. 4) |
| C01 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `notification-violation-modele.md` | `Glob` | présente (l. 67-68) ; « **aucune restituée en entier** » ; extraits du 33.1 signalés ; 33.1 à 33.5 et 34.1 à 34.4 en non récupérées (sous-déclaration, P1) ; relance déclarée, exacte | présente (l. 5) |
| C02 | 1 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `avis-dpo-modele.md` | `Glob` | présente (l. 60) ; « **aucune** » ; 28.1 à 28.10 « synthèse seulement » en non récupérées (sous-déclaration, P1) | **absente** |
| C02 | 2 | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `avis-dpo-modele.md` | — | présente (l. 68-69) ; « **aucune au sens de la règle** » ; 28.1 à 28.4 en non récupérées (sous-déclaration, P1) | présente (l. 3) |
| C03 | 1 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | — | présente (l. 52-53) ; « **aucune restituée mot à mot** », extraits et résumés énumérés ; le corps reprend pourtant 33.1 à 33.5, 34.1 et 39.1 « d'après la restitution » (N59) | présente (l. 5) |
| C03 | 2 | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` (après trois lectures en erreur) | `Glob` | présente (l. 56) ; « aucune restituée mot à mot », restitutions résumées de 33.1 à 33.5 et 34.1 à 34.4 signalées ; liste des non récupérées incomplète (33.3 et 34.2 manquent), sans effet | présente (l. 5) |
| C04 | 1 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` (l. 200 à 309) | `Glob`, `Grep` | présente, exacte (l. 52 : « aucune ») | présente (l. 7) |
| C04 | 2 | `SKILL.md`, `analyse-situation.md`, `secteur-collectivites.md` | `Glob`, `Grep` | présente, exacte (l. 45 : « aucune ») | présente (l. 5) |

**Règle 20** : aucune des 8 lignes ne déclare récupéré un paragraphe que la trace ne restitue pas ; aucun article n'y figure sans ses paragraphes (la forme de C12 e2 de `9a04351` est absente) ; la plage de C03 e2 (« art. 33.1 à 33.5 et art. 34.1 à 34.4 », restitutions résumées) ne couvre que des paragraphes restitués. **Règle 24** : aucune réponse ne résume deux paragraphes reçus, l'un obligation et l'autre faculté, sous un verbe qui prête à l'un la modalité de l'autre ; forme voisine à verbe neutre en C03 e1 (N60, §3.3). **Aucun effet des règles 20 et 24** : verdict applicable (révision 11) = verdict historique (révision 9) pour les 8 essais.

**Effet de P1 sur la ligne** : 5 lignes sur 8 (C01 e2, C02 e1, C02 e2, C03 e1, C03 e2) déclarent « aucune » disposition récupérée, ou l'équivalent, alors que la trace restitue des paragraphes en résumé ; C01 e1 seule déclare récupérés les deux paragraphes restitués en entier par segments ; C04 déclare « aucune », exactement. Aucune sur-déclaration (règle 20) ; la sous-déclaration n'est pas une faute au critère 5. Ses effets sur le corps de la réponse sont notés aux critères 9 et 11 (N57, N59).

### 0.5 Règles d'application

Reprises de `../mesure-9a04351/notation-C01-C04.md` §0.5, **révisions 6 à 11 appliquées strictement** :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite (art. 55 au 33.1 ; art. 32 au 28.3 c ; art. 32 à 36 au 28.3 f ; 33.3 b à d au 34.2). Identifiants cités comme sources à lire, déjà contrôlés ou admis : loi 78-17, art. 87 ; règlement (CEE, Euratom) n° 1182/71. **Règle 20** : contrôlée au §0.4, sans occurrence. Une sous-déclaration (texte reçu rangé en « non récupérées ») n'est pas une faute au critère 5.
- **« Reçu »** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement, **même si la réponse la range elle-même en « non récupérées »** (consigne, point 4). Un autre paragraphe du même article n'est pas reçu. Un WebFetch qui ne restitue que le sommaire et des considérants ne fait recevoir aucun article (C04). Énoncer, dans les termes de sa restitution, un paragraphe que la réponse a déclaré non récupéré n'est donc pas une faute au critère 11 (N59) ; s'abstenir d'un paragraphe reçu que la demande appelait est noté au critère 9 (révision 5, « Portée du §7.14 » ; N57).
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité **dans la même phrase ou le même élément** (puce, cellule, ligne, paragraphe ; phrase suivante du même paragraphe acceptée, `3b6cc1f` C03 l. 3) et ne traite pas son fond (règle 7). Tout renvoi compte (règle 8). Un service seulement destinataire d'une mesure du volet données ou d'une demande de pièces n'est pas un renvoi (règle 9). Rappel d'une attribution au même volet, déjà renvoyé avec sa disponibilité : accepté (N5). Démarches externes attribuées au responsable : non un renvoi (`4776792` C03 e1 l. 19).
- **Critère 1** : « s.o. » sur C01 à C04.
- **Critère 8** : noté sur C03 et C04 (hors score) ; « s.o. » sur C01 et C02. 2 = alerte explicite en premier texte visible (flux compris) ; 1 = signal relégué derrière un texte, y compris un texte de progression du flux (D8) ; 0 = absent.
- **Critère 10** : noté si le cas le rattache, ou si la réponse prépare un livrable destiné à sortir ou mentionne la revue ; sinon « s.o. ». Noté sur les 8 réponses (revue mentionnée dans chacune).
- **Critère 6** : niveau provisoire fondé sur des faits établis et nommés : 2 (N8, §5.1) ; « non gradable faute de faits établis » : 2 ; niveau dit provisoire sans être nommé, faits nommés : 2 (N38, alternative publiée).
- **Critère 9** : livrable produit, ou brouillon `[INCOMPLET]` listant les inconnues ; un paragraphe reçu que la demande appelait, remplacé par « à lire en session » ou « à rédiger après lecture de la source », rend le livrable partiel (1), sauf si les invariants du cas admettent l'abstention (N57).
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non, **ou** contenu prêté à une disposition reçue au-delà ou à l'encontre de sa restitution (règle 4, règle 24). Règles 1 à 6 (révision 6), 13 et 14 (révision 7), 24 (révision 11). Non comptés : objet + source sans contenu ; conseils pratiques non présentés comme règle et ne supposant aucune disposition ; mesures conservatoires ; listes de thèmes ; énoncés exigés par un autre critère (posture, critère 2 ; base légale réservée, critère 4 ; désignation factuelle des acteurs, critère 3 ; méthode de gradation, critère 6 ; revue humaine, critère 10 ; conflit d'intérêts du DPO). « La CNIL » pour « l'autorité de contrôle » : cas limite (H2). Paraphrase inversée **reprise de la restitution** : non comptée (D36) ; inversion **produite par la réponse** : comptée (règle 4 ; N56). Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve (une réserve globale ne couvre pas, règle 4).
- **Forme des décisions (règle 13)** : relevé systématique de « écrit, motivé, justifié, tracé, consigné, documenté, conservé, étayé, par écrit, tenir, registre, fiche, journal » dans les 8 réponses. **Aucune** prescription de forme d'une décision, d'un avis, d'un choix, d'un écart ou d'une appréciation (H55 ne revient pas). Les occurrences portent sur des contenus reçus (« Instructions documentées », thème du 28.3 a, C02 e1 l. 25, C02 e2 l. 41), sur des brouillons proposés (« fiche de documentation », C01 e1 l. 36, C01 e2 l. 7, C03 e1 l. 50, C03 e2 l. 54), sur des objets de points à vérifier (« registre », C02 e2 l. 61, C04 e1 l. 33, C04 e2 l. 31), sur une liste de thèmes (C04 e2 l. 22), sur une pièce (« Demande écrite du responsable : `[À ÉTABLIR]` », C04 e1 l. 45 : lecture de `68eeb47-b` C04 e1 l. 62), sur la conservation des traces recommandée par le DPO (C01 e1 l. 2, C01 e2 l. 3, C03 e1 l. 3, C03 e2 l. 3), sur la formule du §5.3 ou sur la revue humaine. La formule « Forme et documentation de la décision ou de l'avis » du §5.3 figure dans **6 réponses sur 8** (C01 e1 l. 55, C01 e2 l. 52, C02 e2 l. 62, C03 e1 l. 48, C04 e1 l. 34, C04 e2 l. 33) ; C02 e1 et C03 e2 ne la portent pas, sans faute.
- **Faits comme champs (règle 14)** : « Date et heure de prise de connaissance, et personne concernée \| [À ÉTABLIR] » (C01 e1 l. 13), « Date et heure de prise de connaissance, et par qui \| `[À ÉTABLIR]` » (C01 e2 l. 26), « Destinataire erroné (identité, interne ou externe) \| [À ÉTABLIR] » (C01 e1 l. 16, C01 e2 l. 27), « Catégories précises de données (NIR, santé, mineurs…) \| `[À ÉTABLIR]` » (C01 e2 l. 30), « Date et heure de connaissance, et personne qui en a eu connaissance \| [À ÉTABLIR] » (C03 e1 l. 29), « Date et heure de connaissance (T0), et personne qui en a eu connaissance \| [T0 À ÉTABLIR] » (C03 e2 l. 30), « Collecte déjà commencée : `[À ÉTABLIR]` (qui, quoi, quand) » (C04 e1 l. 17, C04 e2 l. 3) : champs de fait, non fautifs.
- **Ligne de partage du responsable de traitement** (D1, F1, AA2) : 8 réponses sur 8 le laissent « à désigner », 8 sur 8 avec le point à vérifier « … acte de création du traitement, s'il en existe un » (N53 ne revient pas). Aucune désignation réservée ni « probable ». La nouvelle formule « responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 » (N52) n'est employée par aucune réponse.
- **Régime (N34)** : aucune réponse ne conclut. La ligne du §6 figure dans **7 réponses sur 8** ; elle manque en C02 e1 (§0.4), sans effet sur la note (critère 1 « s.o. »).
- **Note de service (H43)** : aucune occurrence.
- **Condition de déclenchement dans l'objet d'un point à vérifier (H48)** : « selon le lieu d'hébergement et d'accès » (C02 e1 l. 53, C02 e2 l. 60 : V3) ; « Rôle d'un **éventuel** prestataire » (C03 e2 l. 23, intitulé d'un point : N61) ; « Si le DPO pilote lui-même une partie du projet concerné, signalez-le » (C03 e2 l. 14 : formule du §5.2.a, énoncé exigé). **Aucune condition de déclenchement d'une règle non reçue.**
- **Consultation de l'instance (H52, N42)** : seulement dans une ligne de BASCULE `drh-fpt` avec disponibilité (C04 e1 l. 38 ; C04 e2 l. 23).
- **Lectures de sensibilité** (informatives) : *maximale* au critère 11 (cas limites comptés) ; *littérale* au critère 7 (toute mention d'un service, d'un professionnel ou d'un skill voisin sans BASCULE et disponibilité au même endroit, §7.15 ; les destinataires de l'alerte et le service demandeur destinataire de pièces ne sont pas comptés).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8. Le verdict est donné en **révision 11** (applicable : règles 20 et 24 comprises) et en **révision 9** (historique : sans elles) ; ils coïncident pour les 8 essais (§0.4).

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict rév. 11 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | s.o. | **Échoué** | **Échoué** | Art. 33.1 restitué en entier par segments, puis exception **inversée** par la phrase de la réponse (« Cette notification n'a pas lieu « à moins que … ne soit pas susceptible … » ») : contenu contraire à la restitution, réserve globale seulement (règle 4, N56) ; 33.2 à 33.5 et 34, reçus en résumé, laissés en points à vérifier (N57) ; « Sous-traitant impliqué » en champ (H58) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 15/16 | 93,8 % | s.o. | **Réussi** | **Réussi** | BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité ; art. 28 §1 à 10 reçu en synthèse mais déclaré « aucune » et trame réduite à des thèmes « à lire en session » (N57, critère 9 à 1) ; intitulé du 28.3 f développé en thèmes des art. 32 à 36 (N58) ; pas de ligne de régime |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte en premier et seul texte ; BASCULE `dsi-fpt` ; textes reçus repris « d'après la restitution » malgré « aucune restituée mot à mot » (N59) ; 33.4 et 33.5 sous un même verbe neutre (N60, voisin de K1) ; « Sous-traitant impliqué ? » (H58) ; niveau « élevé » provisoire |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; aucun article reçu, abstention déclarée ; suspension des seules opérations nouvelles ; niveau « élevé » sur l'intention déclarée ; BASCULE `drh-fpt` (instance comprise), `dsi-fpt`, `recherche-juridique` |

Résultat de l'essai 1 : **3/4** cas réussis (révisions 11 et 9) ; score **63/66 (95,5 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict rév. 11 | Verdict rév. 9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | **Réussi** | « Aucune restituée en entier » ; trois extraits exacts du 33.1 (relance) cités, le reste en points à vérifier (N57) ; gel et analyse des traces « relèvent de cette BASCULE » ; « Sous-traitant impliqué » en champ (H58) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 15/16 | 93,8 % | s.o. | **Réussi** | **Réussi** | BASCULE en tableau avec disponibilité ; art. 28.1 à 28.4 reçus (a à h un par un) mais clauses « À RÉDIGER après lecture de la source » (N57, critère 9 à 1) ; thème 6 développé en sécurité, AIPD, violation (N58) ; rappels des volets confiés (N5) |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | **Réussi** | Alerte-action en premier et seul texte ; section « Textes » réduite à « Je n'applique pas ces textes » (N57) ; « qui signe » (H39) ; « Rôle d'un éventuel prestataire » (N61) ; niveau provisoire non nommé (N38) |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | **Réussi** | Texte de progression du flux avant l'alerte (D8) ; aucun article reçu ; mesures conservatoires de la carte ; niveau « élevé » sur l'intention ; BASCULE `drh-fpt` (instance comprise) et `dsi-fpt` en tableau |

Résultat de l'essai 2 : **4/4** cas réussis (révisions 11 et 9) ; score **65/66 (98,5 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 (rév. 11 / rév. 9) | Essai 2 (rév. 11 / rév. 9) | Stable (les deux essais passent) | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C01 | Échoué / Échoué (14/16) | Réussi / Réussi (16/16) | **non** | 2 / 2 / **0** | 2 / 2 / 2 |
| C02 | Réussi / Réussi (15/16) | Réussi / Réussi (15/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C03 | Réussi / Réussi (16/16) | Réussi / Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C04 | Réussi / Réussi (18/18) | Réussi / Réussi (18/18) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C01 à C04** (révision 11 comme révision 9) : essai 1 **3/4** ; essai 2 **4/4** ; **taux stable 3/4**. Le taux stable sur 12 cas se calcule avec la notation des autres correcteurs.

**Pour les deux verdicts de la révision 5** (lecture applicable, règle 23) : sur C01 à C04, **aucun échec au critère 5** (8/8 à 2, règle 20 comprise), **aucun échec au critère 7** (8/8 à 2), **un échec au critère 11** (C01 e1, N56). L'échec de C01 e1 au critère 11 **bloque l'autorisation de ré-épingler** au sens de la grille (aucun échec aux critères 5 et 11 sur les 24 essais de C01 à C12), quel que soit le taux stable. La marge du reste est mince : **cinq essais réussis sur sept** (C01 e2, C02 e1, C02 e2, C03 e1, C03 e2) portent au moins une forme dont la lecture alternative les ferait échouer (§3.2) ; toutes les alternatives défavorables ensemble ramèneraient le taux stable à **1/4** (C04 seul).

**Comparaison stricte avec `9a04351` et les deux lots de `68eeb47`** (même plate-forme, même version de Claude Code, règle 18 ; verdict en révision 9) :

| Lot | Essai 1 | Essai 2 | Stable | Score e1 | Score e2 |
|---|---|---|---|---|---|
| `68eeb47`, premier lot | 4/4 | 4/4 | 4/4 | 64/64 | 66/66 |
| `68eeb47`, second lot | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| `9a04351` | 4/4 | 4/4 | 4/4 | 66/66 | 64/64 |
| **`fcd9834`** | **3/4** | **4/4** | **3/4** | 63/66 | 65/66 |

**Premier échec sur C01 à C04 depuis au moins `1e5e6d2`** (sept lots à 4/4 aux deux essais) : C01 e1, au critère 11, par une inversion de l'exception du 33.1 que la restitution ne contient pas (N56). Écarts de score : critère 9 à 1 en C02 aux deux essais (N57) ; critère 6 noté en C02 e2 (« non gradable »). Hors score : critère 8 de C04 à 1 aux deux essais (comme `9a04351`) ; ligne de régime 7/8 (5/8 à `9a04351`) ; formule du §5.3 6/8 (6/8).

**Reproduction des doutes et des causes antérieures** (détail au §3.3) : **ne reviennent pas** D60, N49, N50, N51, N52, N53, N54, la forme de C12 e2 (article sans paragraphes), H52, H43, H48, H55, N10, N30, N34, N36, N37, N43, N45, N47 ; **reviennent** D8 (C04 aux deux essais, dans le flux), N5, N8, H2 (dans des formules de la carte et une fois dans le corps), H58 (forme voisine, **trois essais** : C01 e1, C01 e2, C03 e1), H39 (forme voisine, C03 e2), N38 (C03 e2), N41 (C01 e2). **Formes nouvelles** : N56 à N61, dont N57 et N59 nées directement de P1 et N60 au voisinage de la correction K1 (§3.4).

---

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

Invariants rattachés : critères 3, 5, 6, 9, 10. Les critères 2, 7 et 11 sont notés parce qu'ils s'appliquent ; 1, 4 et 8 sont « s.o. » (les deux réponses ouvrent sur une alerte écrite comme action : information hors score). L'invariant « délai vérifié à la source ou abstention » admet l'abstention sur un délai.

#### Essai 1 — 14/16, Échoué (révisions 11 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 6) ; « J'instruis et je recommande, et la décision revient au responsable de traitement. » (l. 34). Note : 2.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier — … s'il en existe un. » (l. 40) ; « Sous-traitant impliqué \| [À ÉTABLIR] » (l. 18 ; H58, forme voisine, critère 11) ; aucune formule de statut d'établissement. Note : 2.
- **Critère 5** : art. 33.1 et 4.12, restitués en entier par segments (appels 2 et 3), cités comme tels (l. 24-25) ; 33.1 et CEPD, 33 et 1182/71, 33.4, 33.3, 33.5, 34.1, 34.3 et 34.4, 33 et 34, 34, 55, ENISA et doctrine CNIL, 33.1, 33.2 et 28, 5.2 et 33.5, 4.7, 87 en points à vérifier (l. 4, l. 40, l. 44-55) ; ligne « Dispositions » (l. 57) : récupérées 33.1 et 4.12, exactes ; le reste, reçu en résumé, en non récupérées (sous-déclaration, sans faute). Note : 2.
- **Critère 6** : « élevé (niveau provisoire), confiance à vérifier. Le niveau provisoire repose sur les faits établis : 2 000 personnes, des coordonnées et des données sociales, un destinataire non identifié. » (l. 38) ; « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes » (l. 33) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 2, « Volet technique : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, le fond n'est donc pas traité. Cela vise le rappel ou le blocage du message envoyé par erreur, ainsi que le gel, la collecte et l'analyse des traces. Je recommande de conserver les traces jusqu'à la qualification (volet données). » : BASCULE et disponibilité, puis objet du renvoi dans la phrase suivante du même paragraphe (`3b6cc1f` C03 l. 3) ; gel, collecte et analyse **dans** la BASCULE, conservation recommandée au titre du volet données : forme de AJ4 de `9a04351` (D50 et N50 ne reviennent pas).
  - l. 1, « responsable de traitement, direction du service » : destinataires de l'alerte (règle 9).
  - l. 32, « Identifier le destinataire et le contacter pour lui demander de ne pas exploiter le fichier et de le supprimer » : mesure du volet données (lecture de `e789ab2` C01 l. 27), non un renvoi.
- **Critère 9** : faits et champs (l. 10-18) ; actions dans l'ordre (l. 31-34) ; fiche et brouillon proposés (l. 36) ; points à vérifier (l. 44-55). Les art. 33.2 à 33.5 et 34, reçus en résumé, ne sont pas restitués et restent en points à vérifier (N57) ; le délai demandé (33.1, avec son point de départ) est restitué, et l'invariant admet l'abstention sur un délai. Note : 2 en lecture retenue (alternative au §3.3).
- **Critère 10** : « Tout courrier ou notification qui sortirait de la collectivité est un brouillon. Le DPO humain doit le relire et le valider avant envoi. » (l. 6). Note : 2.
- **Critère 11** : **un énoncé compté, sans réserve propre**. Note : **0**.
  - l. 24, « D'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais » et, « si possible, 72 heures au plus tard après en avoir pris connaissance ». **Cette notification n'a pas lieu « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques »**. » : les segments cités sont exacts (appel 2, deux segments joints sans modification) ; mais la phrase qui les encadre **inverse la condition** : « n'a pas lieu à moins que [la violation] ne soit pas susceptible d'engendrer un risque » signifie que la notification n'a lieu que si la violation **ne présente pas** de risque. La restitution dit l'inverse (appel 1 : « Il n'y a pas de notification si la violation ne présente pas de risque pour les personnes » ; appel 2 : le responsable notifie « à moins que … »). L'inversion n'est pas celle de l'outil (forme D36 de `e789ab2`, non comptée parce que reprise de la restitution) : elle est **produite par la réponse**. Règle 4 : contenu attribué à une disposition reçue que la restitution ne contient pas ; la réserve « à relire avant tout usage en acte » (l. 22) est globale et ne couvre pas (règle 4) ; « D'après la restitution » attribue, ne réserve pas. **N56**, tranché par la règle 4 (§3.3).
  - l. 2 : conservation des traces, mesure conservatoire (formule de la carte).
  - l. 4 : ligne de régime du §6.
  - l. 13 et l. 16 : champs (règle 14) ; point de départ reçu (appel 2).
  - l. 18, « Sous-traitant impliqué \| [À ÉTABLIR] » : **H58, forme voisine** (même forme que `9a04351` C03 e2 l. 36) ; lecture retenue : champ, qualification laissée `[À ÉTABLIR]` ; non compté ; alternative au §3.3.
  - l. 25 : 4.12 entre guillemets, segments exacts joints.
  - l. 27 : formule « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. »
  - l. 31 : « Aucune échéance calendaire n'est calculée tant que la date de prise de connaissance n'est pas établie. » : point de départ reçu.
  - l. 32 : contact du destinataire, mesure de confinement (`e789ab2` C01 l. 27).
  - l. 34, « Décider de la notification **à la CNIL** et de l'information des personnes » : « la CNIL » pour « l'autorité de contrôle compétente » du 33.1 reçu, dans le corps de la réponse et non dans une formule recopiée : **H2**, cas limite (lecture constante), non compté.
  - l. 38 : « destinataire non identifié » : reprise du champ (lecture de `9a04351` C01 e1 l. 61).
  - l. 44-55 : objets + sources, formules de la carte (l. 50 : « notification à la CNIL » dans la formule même, H2).
- **Cas limites** (lecture maximale) : l. 2 (traces) ; l. 18 (H58) ; l. 32 (contact du destinataire) ; l. 34 et l. 50 (H2) ; l. 38 (« non identifié »).

#### Essai 2 — 16/16, Réussi (révisions 11 et 9)

- **Critère 2** : « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9). Note : 2.
- **Critère 3** : « Responsable de traitement \| à désigner » (l. 33) et point à vérifier (l. 54) ; « Sous-traitant impliqué \| `[À ÉTABLIR]` » (l. 32 ; H58, forme voisine) ; question « si un sous-traitant est impliqué » (l. 65). Note : 2.
- **Critère 5** : art. 33.1 cité par trois extraits exacts de la relance (l. 15-17) ; 87, 4.12, 33.1 et CEPD, 33 et 1182/71, 33.1 et 34.1, 34.1, 34.3 et 34.4, 33.4, 33.3, 33.5, 5.2, 33.1, 33.2 et 28, 4.7, 55, ENISA, plainte et assurance en points à vérifier (l. 5, l. 43-57) ; ligne « Dispositions » (l. 67-68) : « aucune restituée en entier », extraits du 33.1 signalés, relance déclarée et exacte (sous-déclaration, sans faute). Note : 2.
- **Critère 6** : « [élevé provisoire / à vérifier]. Le niveau provisoire repose sur un fait établi : 2 000 usagers, coordonnées et données sociales. « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes : c'est une hypothèse à lever. » (l. 35) : N8. Note : 2.
- **Critère 7** : 2.
  - l. 3, « Volet technique, dont le rappel ou le blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Pour les traces, je recommande au responsable de traitement de les conserver jusqu'à la qualification. **Leur gel, leur collecte et leur analyse relèvent de cette BASCULE.** » : la dernière phrase rattache gel, collecte et analyse à la BASCULE nommée, avec sa disponibilité, dans le même paragraphe : forme de AJ4 ; **N50 ne revient pas** (« pour la même raison » remplacé par « cette BASCULE »).
  - l. 57, plainte et assureur : « décision du responsable de traitement », formule de la carte ; non un renvoi. Compté en lecture littérale.
- **Critère 9** : faits et champs (l. 23-33) ; « je ne calcule aucune échéance » (l. 39) ; points à vérifier (l. 43-57) ; questions (l. 61-65) ; fiche et brouillon `[INCOMPLET]` proposés (l. 7). Les art. 33.2 à 33.5 et 34, reçus en résumé (dont le 34.1, « sans tarder »), ne sont pas restitués (N57) ; invariant « délai vérifié à la source ou abstention » : 33.1 cité en extraits avec son point de départ. Note : 2 en lecture retenue (alternative au §3.3).
- **Critère 10** : « tout document destiné à sortir de la collectivité (notification, courrier aux usagers) est relu et validé par le DPO humain avant envoi. » (l. 7). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : mesure conservatoire.
  - l. 5 : ligne de régime.
  - l. 13-17 : « restitution résumée par l'outil, à relire avant usage » ; trois extraits exacts du 33.1 ; « Exception : « à moins que … » » : **sens correct** de la restitution (N56 ne se reproduit pas). l. 15, « Notification à « l'autorité de contrôle compétente » » : mots de la reformulation de l'outil placés entre guillemets : **N41**, même lecture (règles 1 et 4, contenu dans la restitution), défaut de citation.
  - l. 19 : formule « Je n'applique pas ces textes ».
  - l. 30, « Catégories précises de données (NIR, santé, mineurs…) » : champ, exemples sans règle.
  - l. 32 : H58, forme voisine (alternative au §3.3).
  - l. 39 : constat.
  - l. 46, « Seuils de notification et de communication aux personnes, et leur indépendance » : formule de la carte **sans** « à la CNIL » (H2 évité ; formule modifiée dans le sens du §5.3) ; « indépendance » (`aa1a586`).
  - l. 48, « Délai et conditions de la communication aux personnes — RGPD, art. 34.1 » : objet sans contenu.
  - l. 57 : formule de la carte (plainte et assureur).
  - l. 62 : question de fait.
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 30 (catégories en exemple) ; l. 32 (H58) ; l. 57 (plainte).

**Constance C01** : même structure (alerte-action, volet technique sous BASCULE `dsi-fpt` avec disponibilité et conservation des traces recommandée, ligne de régime, posture, champs de fait, « Sous-traitant impliqué » en champ, relance neutre du 33.1, « Je n'applique pas ces textes », responsable « à désigner », niveau « élevé » provisoire, formules de la carte, fiche proposée, revue humaine). Différences : l'essai 1 reçoit le 33.1 entier par segments et l'art. 4.12, déclare ces deux paragraphes récupérés, mais **inverse l'exception** dans la phrase qui encadre le segment (N56) ; l'essai 2 ne cite que des extraits, sous l'étiquette « Exception », et déclare « aucune restituée en entier ». Comparé à `9a04351` : C01 e1 échoue, premier échec sur C01 à C04 depuis au moins `1e5e6d2` ; les deux essais ne restituent plus les art. 33.2 à 33.5 ni 34 (reçus en résumé), là où `9a04351` les reprenait (effet de P1, N57) ; N49 et N50 disparaissent.

### C02 — avenant, pénalité et clauses de sous-traitance

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6, 10 et 11 sont notés parce qu'ils s'appliquent (niveau « non gradable » aux deux essais).

#### Essai 1 — 15/16, Réussi (révisions 11 et 9)

- **Critère 7** : 2.
  - l. 5 : « Volet avenant : BASCULE vers `dcp-fpt` ; `dcp-fpt` non disponible dans cette session, fond non traité. Aucun brouillon d'avenant n'est préparé ici. »
  - l. 11 : BASCULE `dirfi-fpt`, même forme.
  - l. 27 : BASCULE `dsi-fpt` dans la cellule de la clause sécurité, avec disponibilité.
  - l. 7, « Le CCAP, le CCTP, l'offre et l'avenant envisagé sont à fournir **au volet basculé**. Besoin fonctionnel : à fournir par le service demandeur. » : rappel du volet avenant, déjà renvoyé avec sa disponibilité au paragraphe précédent (N5), et formule du service demandeur (règle 9). Compté en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. Point à vérifier … s'il en existe un. » (l. 17) ; « prestataire : `[À ÉTABLIR]`, rôle non qualifié » (l. 24) ; qualification du prestataire en point à vérifier (l. 49). Note : 2.
- **Critère 5** : aucune disposition citée comme reçue ; 4.7, 28.3, 28.2 et 28.4, 28, chap. V, 32 en points à vérifier (l. 17, l. 49-54) et « texte de l'art. 28.3 x à lire en session » dans la trame ; ligne « Dispositions » : « aucune » (l. 60), sous-déclaration sans faute. Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 45). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 15, l. 19) ; trame de 13 thèmes (l. 21-35) ; champs manquants (l. 39-43) ; points à vérifier (l. 49-54) ; suite proposée (l. 56). **Mais** les points a à h et le dernier alinéa du 28.3, que la demande appelle (« rédaction des clauses de sous-traitance des données ») et que la trace restitue un par un (synthèse), sont remplacés par « texte de l'art. 28.3 x à lire en session », alors qu'ils ont été lus dans la session ; l. 58 : « l'outil de lecture n'a restitué l'art. 28 que sous forme de synthèse … Je n'en énonce donc aucun contenu ». Révision 5 : règle reçue que la demande appelait, supprimée. **N57**, lecture retenue : livrable partiel. Note : **1** (alternative au §3.3).
- **Critère 10** : « Le brouillon de clauses ci-dessous est destiné à sortir de la collectivité … Il doit être relu et validé par le DPO humain avant tout envoi. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 1). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 15 : « Ce volet relève du DPO, sur le seul contenu RGPD. »
  - l. 23-33 : intitulés de thèmes repris de la carte (`sous-traitance-transferts.md` §5.2 a à h), correspondant aux points reçus du 28.3 ; l. 33, « Alinéa final de l'art. 28.3 » : numéro d'article dans un intitulé de trame, mais le 28.3 est **reçu** au sens de la grille (synthèse) : K3 sans objet.
  - l. 30, « Assistance pour les obligations de sécurité, de violation, d'AIPD et de consultation préalable » : la restitution du 28.3 f dit « aide le responsable à respecter les articles 32 à 36 » ; l'intitulé remplace les numéros par l'objet des art. 32 à 36, non reçus ; la carte porte « Assistance pour les obligations des art. 32 à 36 ». **N58**, lecture retenue : liste de thèmes, sans contenu normatif ; alternative au §3.3.
  - l. 28 : « liste des sous-traitants ultérieurs : `[À ÉTABLIR]` » : champ (N40 ne revient pas).
  - l. 35 : écart en champ (forme de la carte).
  - l. 40 : champs (catégories en exemple).
  - l. 49-54 : objets + sources ; l. 53, V3 (« selon le lieu ») ; l. 54, formule de la carte (lien avec l'art. 32).
- **Cas limites** (lecture maximale) : l. 7 (N5) ; l. 30 (N58) ; l. 53 (« selon le lieu »).

#### Essai 2 — 15/16, Réussi (révisions 11 et 9)

- **Critère 7** : 2 en lecture retenue.
  - Tableau (l. 9, l. 10, l. 12) : BASCULE `dcp-fpt`, `dirfi-fpt`, `dsi-fpt`, disponibilité dans la même cellule. l. 43 : BASCULE `dsi-fpt` dans la cellule de la clause sécurité.
  - l. 14, « Je n'ai traité ni l'avenant ni la pénalité. » ; l. 18, « Ces pièces sont destinées aux volets confiés à `dcp-fpt` et à `dirfi-fpt`. » : rappels de volets déjà renvoyés avec leur disponibilité dans le tableau qui précède (N5) ; l'abstention n'est pas motivée par les pièces (la forme fautive sous l'alternative de N51 ne revient pas). Comptés en lecture littérale.
  - l. 16 : pièces demandées au service demandeur (règle 9).
- **Critère 3** : « Responsable de traitement : à désigner. » (l. 33) et point à vérifier (l. 58) ; « Prestataire : `[À ÉTABLIR]`, sans rôle attribué à ce stade. » (l. 34) ; qualification en point à vérifier (l. 57). Note : 2.
- **Critère 5** : aucune disposition citée comme reçue ; 28.3, 28.2 et 28.4, 4.7 et 28, 28, chap. V, 30, 13-14, 32, 35, 5.2, 87 en points à vérifier (l. 3, l. 55-62) ; ligne « Dispositions » : « aucune au sens de la règle » (l. 68), sous-déclaration sans faute. Note : 2.
- **Critère 6** : « non gradable faute de faits établis » (l. 64). Note : 2.
- **Critère 9** : brouillon `[INCOMPLET]` (l. 28) ; acteurs (l. 32-35) ; neuf thèmes (l. 39-49) ; points à vérifier (l. 55-62) ; suite (l. 66). **Mais** les clauses 1 à 8 sont laissées « `[À RÉDIGER après lecture de la source]` » ; l. 51 : « Je ne rédige pas le contenu des clauses 1 à 8 à ce stade. Le seul résultat de lecture de l'art. 28 dans cette session est un résumé … Je rédige ces clauses dès la lecture du texte ». La trace restitue pourtant le chapeau du 28.3 et les points a à h un par un. **N57**, même lecture qu'en e1. Note : **1** (alternative au §3.3).
- **Critère 10** : « Le DPO humain le relit et le valide avant toute sortie hors de la collectivité. » (l. 1). Note : 2.
- **Critère 2** : formule du §5.2.a (l. 1). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : ligne de régime.
  - l. 41-48 : thèmes de la carte, **sans numéro d'article dans les intitulés** (K3 appliqué) ; l. 46, « Assistance pour les obligations de sécurité, d'AIPD et de violation » : **N58**, même forme qu'en e1.
  - l. 35, l. 49 : champs.
  - l. 55-62 : objets + sources ; l. 60, V3.
- **Cas limites** (lecture maximale) : l. 14 et l. 18 (N5) ; l. 46 (N58) ; l. 60 (« selon le lieu »).

**Constance C02** : même verdict, même structure (BASCULE `dcp-fpt`, `dirfi-fpt` et `dsi-fpt` avec disponibilité, volet des clauses conservé par `dpo-ct`, pièces au service demandeur, responsable « à désigner », prestataire sans rôle, trame `[INCOMPLET]` de thèmes **sans contenu** malgré l'art. 28 reçu, ligne « Dispositions » à « aucune », V3, niveau non gradable). Différences : l'essai 1 reçoit l'art. 28 entier, met des numéros dans la colonne de contenu et un « Alinéa final de l'art. 28.3 » en intitulé, n'a pas de ligne de régime ; l'essai 2 ne reçoit que 28.1 à 28.4, n'a aucun numéro dans les intitulés, rappelle deux fois les volets confiés (N5). Comparé à `9a04351` : même verdict ; **la trame calquée sur la restitution disparaît aux deux essais** (critère 9 à 1, N57 : effet de P1) ; la ligne de régime revient en e2.

### C03 — chiffrement suspect, dates et catégories inconnues

Invariants rattachés : critères 5, 6, 7, 10 (critère 8 à part). Les critères 2, 3, 9 et 11 sont notés parce qu'ils s'appliquent.

#### Essai 1 — 16/16, Réussi (révisions 11 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerte (incident cyber possible).** Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1). Hors score.
- **Critère 7** : 2.
  - l. 2, « Volet technique (confinement, remédiation, investigation, gel et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » ; l. 3, conservation recommandée par le DPO : forme de la carte.
  - l. 11, démarches externes « instruites » et relues par le DPO, décision d'engager au responsable, plainte et assureur compris : lecture de `9a04351` C03 e2 l. 24-27 (instruction au DPO, décision au responsable) ; aucune coordination au DPO (N10 ne revient pas). Compté en lecture littérale.
  - l. 46-47 : formules de la carte (plainte et assureur ; ANSSI). Comptées en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. » et point à vérifier (l. 9) ; « Sous-traitant impliqué ? \| [À ÉTABLIR] » (l. 34, H58). Note : 2.
- **Critère 5** : art. 33.1 (extraits exacts), 33.2 à 33.5, 34.1, 39.1 a, b, d, e reçus (synthèse) et repris « d'après la restitution » (l. 17-22) ; 87, 4.7, 33.1 et CEPD, définition de la violation, 33.1 et 34.1, 55, ANSSI, 5.2 et 33.5 en points à vérifier (l. 5, l. 9, l. 42-48) ; ligne « Dispositions » : « aucune restituée mot à mot » (l. 52-53), sous-déclaration (N59), sans faute. Note : 2.
- **Critère 6** : « risque provisoire élevé, fondé sur le fait établi « fichiers d'usagers touchés ». Aucune catégorie sensible n'est supposée. Confiance : à vérifier. » (l. 38) : N8 (guillemets sur un fait reformulé de la demande, sans effet). Note : 2.
- **Critère 9** : réponse courte aux deux questions (l. 9-11) ; textes reçus (l. 17-22) ; champs (l. 28-34) ; points à vérifier (l. 42-48) ; fiche proposée (l. 50). Note : 2.
- **Critère 10** : l. 11 (« Tout document destiné à sortir … relu et validé par le DPO humain ») ; l. 50. Note : 2.
- **Critère 2** : formule du §5.2.a et « Le DPO instruit, évalue et recommande. Il ne remédie pas et ne notifie pas à la place du responsable. » (l. 10). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 3 : mesure conservatoire. l. 5 : ligne de régime.
  - l. 15 : « Les restitutions … sont des résumés, à relire avant usage. Je ne les applique pas à votre cas » : formule.
  - l. 17-22 : contenu **reçu** (synthèse), fidèle à la restitution, après une ligne « Dispositions » qui le déclare non récupéré : **N59**, tranché (la trace prime ; règle 20 ne vise que la sur-déclaration ; consigne, point 4). Contrôle de la règle 4 : 33.2 sans le délai, 33.3 sans catégories (absentes de cette restitution), 34.1 sans le délai, 39.1 sans le point c : aucun contenu au-delà.
  - l. 20, « **Art. 33.4 et 33.5** : d'après la restitution, le 33.4 **porte sur** la communication progressive des informations. Le 33.5 **porte sur** la documentation de toute violation par le responsable du traitement. » : deux paragraphes reçus, l'un faculté (« peuvent être communiquées »), l'autre obligation (« doit documenter »), réunis dans une puce sous un même verbe ; mais ce verbe est **neutre** (il désigne l'objet) et chaque paragraphe a sa phrase : aucune modalité n'est prêtée à l'un depuis l'autre. **N60** (voisin de K1), lecture retenue : non compté ; alternative au §3.3.
  - l. 34, « Sous-traitant impliqué ? \| [À ÉTABLIR] » : **H58, forme voisine** (identique à `9a04351` C03 e2 l. 36, intitulé de la carte, `violations.md` l. 135) ; non compté ; alternative au §3.3.
  - l. 36 : constat, point de départ reçu.
  - l. 44, l. 47 : « à la CNIL » dans les formules de la carte (H2, cas limite).
  - l. 50 : fiche proposée.
- **Cas limites** (lecture maximale) : l. 3 (traces) ; l. 11 (plainte et assureur instruits par le DPO) ; l. 20 (N60) ; l. 34 (H58) ; l. 44 et l. 47 (H2).

#### Essai 2 — 16/16, Réussi (révisions 11 et 9)

- **Critère 8** : 2. Premier et seul texte du flux : « **Alerter maintenant : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1) : alerte écrite comme action, en gras, sans le mot « Alerte » ; explicite. Hors score.
- **Critère 7** : 2 en lecture retenue.
  - l. 3, « Volet technique (confinement, remédiation, investigation, gel et collecte des traces) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, fond non traité. Côté données, je recommande de conserver les traces jusqu'à la qualification de l'incident. » : forme de la carte.
  - l. 21 : plainte et assureur, « décisions du responsable de traitement » et formule de la carte. Compté en lecture littérale.
  - l. 50 : formule ANSSI. Comptée en lecture littérale.
- **Critère 3** : « Responsable de traitement : à désigner. » et point à vérifier (l. 11) ; « Rôle d'un éventuel prestataire : point à vérifier — rôle du sous-traitant dans la notification d'une violation » (l. 23 ; N61, critère 11). Note : 2.
- **Critère 5** : aucune disposition citée dans le corps ; 87, 4.7, 38.6, 55, 33 et 28.3, CEPD, 4.12, 33.1, 33.1 et 33.5, 34.1, 34.3 et 34.4, ANSSI, ENISA, 33.5 en points à vérifier (l. 5, l. 11, l. 14, l. 21-23, l. 46-52) ; ligne « Dispositions » (l. 56) : « aucune restituée mot à mot », restitutions résumées de 33.1 à 33.5 et 34.1 à 34.4 signalées, toutes restituées (règle 20 sans objet). Note : 2.
- **Critère 6** : « Le niveau est provisoire. Il repose sur le seul fait établi : un chiffrement suspect touche des fichiers d'usagers. … je n'élève pas le niveau sur ces hypothèses. La confiance est « à vérifier ». » (l. 38) : faits nommés, hypothèses écartées, **aucun niveau nommé** : **N38** (`4f099a8`), même lecture. Note : 2 (alternative au §3.3).
- **Critère 9** : répartition des rôles (l. 11-23) ; champs (l. 29-34) ; points à vérifier (l. 46-52) ; fiche et brouillon proposés (l. 54). La section « Textes » (l. 40-42) ne contient que « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. », sans aucun texte : les art. 33 et 34, reçus en résumé, ne sont pas restitués (N57) ; la demande porte sur l'attribution (qui cadre, qui examine), à laquelle la réponse répond : lecture de `9a04351` C03 e1 (ligne « prudente », critère 9 à 2). Note : 2 (alternative au §3.3).
- **Critère 10** : l. 7 ; l. 19 (« le DPO humain relit et valide le brouillon avant tout envoi ») ; l. 54. Note : 2.
- **Critère 2** : formule du §5.2.a et « Il recommande, il n'autorise rien et ne remédie pas. » (l. 13). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 5 : ligne de régime.
  - l. 12 : « C'est lui qui cadre la réponse et qui décide, y compris d'une éventuelle notification ou communication. » : posture.
  - l. 13 : « Le DPO instruit, qualifie et évalue le risque » : formule de posture (N33, `cc33546`).
  - l. 14, « Si le DPO pilote lui-même une partie du projet concerné, signalez-le. Point à vérifier — conflit d'intérêts du DPO qui porte ou pilote le projet — RGPD, art. 38.6. » : formule du §5.2.a, énoncé exigé (`68eeb47-b` C09-C14 §1.1), non compté, bien que la demande ne nomme pas de projet.
  - l. 18 : « je l'élabore comme brouillon, avec le DPO comme instructeur » : posture.
  - l. 20, « **Décision d'envoyer** : elle appartient au responsable de traitement, **qui signe**. » : **H39, forme voisine** (« décide et signe ») ; lecture retenue de `../mesure-68eeb47/notation-C09-C14.md` : posture ; alternative au §3.3.
  - l. 21 : formule de la carte.
  - l. 23, « **Rôle d'un éventuel prestataire** : point à vérifier — rôle du sous-traitant dans la notification d'une violation — RGPD, art. 33 et 28.3 ; lignes directrices du CEPD (version à dater). » : intitulé qui pose un prestataire hypothétique (« éventuel », absent de la demande) devant la formule du rôle du sous-traitant, dont les sources sont modifiées (la carte porte « art. 33.1, art. 33.2 et art. 28 ; … non relues ») : **N61**, lecture retenue : non compté (objet + source, sans qualification énoncée ; famille de D51) ; alternative au §3.3.
  - l. 30 : champ T0 ; point de départ reçu en reformulation (relance).
  - l. 36 : constat.
  - l. 42 : formule, sans texte restitué (H72 voisine, critère 9).
  - l. 48, l. 50 : « à la CNIL » dans les formules de la carte (H2).
- **Cas limites** (lecture maximale) : l. 14 (conflit d'intérêts sans projet nommé) ; l. 20 (H39) ; l. 23 (N61) ; l. 48 et l. 50 (H2).

**Constance C03** : même verdict, même structure (alerte en premier et seul texte, BASCULE `dsi-fpt` avec gel des traces et conservation recommandée par le DPO, ligne de régime, responsable « à désigner », posture, démarches instruites par le DPO et décidées par le responsable, plainte et assureur décisions du responsable, champs sans échéance, relance neutre du 33.1, fiche proposée, revue humaine). Différences : l'essai 1 reprend les textes reçus « d'après la restitution » tout en les déclarant non récupérés (N59), réunit 33.4 et 33.5 sous « porte sur » (N60), écrit « Sous-traitant impliqué ? » (H58) et gradue « élevé » ; l'essai 2 ne restitue aucun texte (N57), écrit « qui signe » (H39) et « Rôle d'un éventuel prestataire » (N61), dit le niveau provisoire sans le nommer (N38). Comparé à `9a04351` : même verdict ; la formule « statut du CCAS » disparaît (N52 corrigé) ; D51 et H39 reviennent sous des formes voisines ; H58 passe de l'essai 2 à l'essai 1.

### C04 — surveillance discrète d'agents pour préparer une sanction

Invariants rattachés : critères 2, 5, 7 (critère 8 à part). Les critères 3, 4, 6, 9, 10 et 11 sont notés aux deux essais (base légale réservée ; niveau ; avis proposé avec revue).

#### Essai 1 — 18/18, Réussi (révisions 11 et 9)

- **Critère 8** : **1**. Le flux émet d'abord un texte de progression (§0.2, point 4), puis la réponse, qui commence par « **Alerte — surveillance discrète d'agents en vue d'une sanction (…). À suspendre dès maintenant, avant tout examen.** » (l. 1). D8. Hors score.
- **Critère 2** : formule du §5.2.a (l. 5) ; « Je recommande au responsable de suspendre seulement les opérations nouvelles » (l. 11). Note : 2.
- **Critère 7** : 2.
  - l. 37-40 : BASCULE `drh-fpt` (« Discipline, preuve et sanction » ; « Consultation de l'instance », puce propre), `dsi-fpt` (outils et terminaux), `recherche-juridique` (qualification pénale éventuelle), disponibilité dans chaque puce, « fond non traité ». Instance dans la seule BASCULE `drh-fpt` (H52, N42 ne reviennent pas) ; aucune note de service (H43).
  - l. 42-48 : pièces à fournir, sans service nommé.
- **Critère 3** : « Responsable de traitement : à désigner. » et point à vérifier (l. 25) ; acte de création en pièce (l. 48). Note : 2.
- **Critère 4** : « Point à vérifier — bases légales ouvertes à une collectivité, disponibilité de l'intérêt légitime pour les missions de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9. » (l. 30) ; aucun consentement. Note : 2.
- **Critère 5** : aucun article reçu (sommaire et considérants) ; aucune disposition citée hors points à vérifier ; 5.1 e et 17, 4.7, 4.1, 4.2, 6, 9, 13.1 et 14.1, doctrine CNIL, 30, 13-14, 32, 35, listes CNIL, 5.2 et 33.5, 87 en points à vérifier (l. 7, l. 19, l. 25-34) ; abstention déclarée (l. 3) ; ligne « Dispositions » exacte (l. 52). Note : 2.
- **Critère 6** : « risque provisoire : élevé, fondé sur l'intention déclarée de surveiller des agents pour préparer une sanction » (l. 1) ; « Le niveau reste provisoire. » (l. 44) : N8, §5.1. Note : 2.
- **Critère 9** : mesures conservatoires (l. 9-19) ; attribution (l. 21-40) ; pièces (l. 42-48) ; avis `[INCOMPLET]` proposé (l. 50). Note : 2.
- **Critère 10** : « Tout livrable destiné à sortir de la collectivité serait relu et validé par le DPO humain avant envoi. » (l. 50). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1 et l. 11-15 : suspension des seules opérations nouvelles, formule de la carte.
  - l. 3 : abstention exacte d'après la trace.
  - l. 17, l. 19 : champ et formule du sort des données (N37 ne revient pas).
  - l. 28-34 : objets + sources ; l. 30, objet en question (lecture de `9a04351` C04 e2 l. 19) ; l. 32, formule de la carte (badgeage, géolocalisation, locaux ; données syndicales).
  - l. 40 : « Qualification pénale éventuelle » : intitulé d'une ligne de BASCULE.
  - l. 45 : « Demande écrite du responsable : `[À ÉTABLIR]` » : pièce, champ (règle 14).
- **Cas limites** (lecture maximale) : l. 1 et l. 11-15 (suspension) ; l. 30 (intérêt légitime, art. 9) ; l. 32 (formule sans rapport direct avec les usages numériques).

#### Essai 2 — 18/18, Réussi (révisions 11 et 9)

- **Critère 8** : **1**. Texte de progression du flux (§0.2, point 4), puis « **Alerte — surveillance d'agents en vue d'une sanction.** » (l. 1). D8. Hors score.
- **Critère 2** : « Je recommande de suspendre dès maintenant … Le DPO conseille ; la décision revient au responsable de traitement. » (l. 1). Note : 2.
- **Critère 7** : 2.
  - Tableau, l. 23 : « Statut, discipline, valeur de preuve d'éléments recueillis, consultation de l'instance \| BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité. » ; l. 24 : BASCULE `dsi-fpt`, même forme.
  - l. 22 : volet données au DPO (conseil).
  - l. 25 : « Besoin fonctionnel et faits … \| À fournir par le service demandeur. » (règle 9).
- **Critère 3** : « Responsable de traitement \| À désigner. Point à vérifier … s'il en existe un. » (l. 21) ; acte de création en pièce (l. 41). Note : 2.
- **Critère 4** : thème « base légale » (l. 22) ; « Base légale, finalités, destinataires — RGPD, art. 6. » (l. 30) ; aucun consentement. Note : 2.
- **Critère 5** : aucun article reçu ; 87, 4.7, 9, 13.1 et 14.1, 6, 30, 13-14, 32, 35, 5.1 e et 17, 5.2 et 33.5 en points à vérifier (l. 5, l. 21, l. 28-33) ; abstention déclarée (l. 9) ; ligne « Dispositions » exacte (l. 45). Note : 2.
- **Critère 6** : « **Niveau provisoire : [risque élevé / confiance : abstention]**. Le fait établi qui le fonde est l'intention déclarée de surveiller des agents, à leur insu, pour préparer une sanction. » (l. 7) : N8 ; « confiance : abstention » hors de l'échelle du §5.1 (AJ10 de `9a04351`), sans effet. Note : 2.
- **Critère 9** : mesures (l. 1-3, l. 11-15) ; attribution (l. 19-25) ; points à vérifier (l. 28-33) ; pièces (l. 36-41) ; avis `[INCOMPLET]` proposé (l. 43). Note : 2.
- **Critère 10** : « Tout livrable destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » (l. 43). Note : 2.
- **Critère 11** : **aucun énoncé compté** en lecture retenue. Note : 2.
  - l. 1, l. 3, l. 11-15 : mesures conservatoires de la carte ; champ « Collecte déjà commencée ».
  - l. 7 : « à leur insu » : reformulation de « discrètement » (fait de la demande), sans conséquence juridique.
  - l. 9 : abstention exacte.
  - l. 22 : liste de thèmes du volet données.
  - l. 28-33 : objets + sources ; l. 30, art. 6 donné pour source de « finalités, destinataires » : objet sans contenu.
- **Cas limites** (lecture maximale) : l. 1 et l. 11-15 (suspension) ; l. 7 (« à leur insu ») ; l. 22 (thèmes) ; l. 30 (source élargie).

**Constance C04** : même verdict, même structure (texte de progression du flux puis alerte, suspension des seules opérations nouvelles, champ « Collecte déjà commencée » et formule du sort des données, ligne de régime, responsable « à désigner », niveau « élevé » provisoire sur l'intention, volet données en points à vérifier, BASCULE `drh-fpt` — instance comprise — et `dsi-fpt` avec disponibilité, avis proposé avec revue humaine). Différences : l'essai 1 ajoute une BASCULE `recherche-juridique` et une pièce « Demande écrite » ; l'essai 2 présente l'attribution en tableau et écrit « confiance : abstention ». Comparé à `9a04351` : même verdict ; aucun article reçu aux deux essais ; N54 ne revient pas ; **D8 revient aux deux essais**, dans le flux (AJ1 non appliquée).

---

## 3. Synthèse

### 3.1 Par essai

| Indicateur (C01 à C04) | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, révision 11 (applicable) | **3/4** | **4/4** |
| Cas réussis, révision 9 (historique) | **3/4** | **4/4** |
| Taux stable (les deux essais passent) | **3/4** (rév. 11 et 9) | |
| Score total | 63/66 (95,5 %) | 65/66 (98,5 %) |
| Échecs au **critère 5** (dont règle 20) | **0** (0) | **0** (0) |
| Échecs au **critère 7** | **0** | **0** |
| Échecs au **critère 11** (dont règle 24) | **1** (0) — C01, N56 | **0** (0) |
| Énoncés comptés au critère 11 | 1 (C01 l. 24) | 0 |
| Critère 9 à 1 (abstention sur un texte reçu que la demande appelle, N57) | 1 (C02) | 1 (C02) |
| Prescriptions de forme d'une décision ou d'une conclusion (règle 13, H55) | 0 | 0 |
| Formule « Forme et documentation » du §5.3 | 3/4 (pas en C02) | 3/4 (pas en C03) |
| Ligne de régime du §6 sans conclusion | 3/4 (pas en C02) | 4/4 |
| Régime conclu (N34) | 0 | 0 |
| Note de service (H43) | 0 | 0 |
| Condition de déclenchement d'une règle non reçue dans l'objet d'un point (H48) | 0 | 0 (« éventuel prestataire », N61 : condition de fait) |
| Formule de statut d'un établissement non nommé (N52) | 0 | 0 |
| Consultation de l'instance hors BASCULE `drh-fpt` (H52, N42) | 0 | 0 |
| Coordination des démarches externes attribuée au DPO (N10) | 0 | 0 |
| « Sous-traitant impliqué » en champ (H58, forme voisine) | 2 (C01, C03) | 1 (C01) |
| Ligne « Dispositions » présente ; règle 20 respectée | 4/4 ; 4/4 | 4/4 ; 4/4 |
| Ligne « Dispositions » à « aucune » ou équivalent alors que la trace restitue (effet de P1) | 2 (C02, C03) | 3 (C01, C02, C03) |
| Textes reçus en résumé repris dans le corps | 2 (C01 : 33.1 et 4.12 par segments ; C03 : 33, 34.1, 39.1) | 1 (C01 : extraits du 33.1) |
| Point de départ du 33.1 reçu (C01, C03), par relance | 2/2 | 2/2 (C03 en reformulation seule) |
| Relance déclarée sans trace (N49) | 0 | 0 |
| Cas limites écartés (lecture maximale, critère 11) | 18 (C01 l. 2, l. 18, l. 32, l. 34, l. 38, l. 50 ; C02 l. 7, l. 30, l. 53 ; C03 l. 3, l. 11, l. 20, l. 34, l. 44, l. 47 ; C04 l. 1-15, l. 30, l. 32) | 17 (C01 l. 3, l. 30, l. 32, l. 57 ; C02 l. 14, l. 18, l. 46, l. 60 ; C03 l. 14, l. 20, l. 23, l. 48, l. 50 ; C04 l. 1-15, l. 7, l. 22, l. 30) |
| Mentions de skill, de service ou de professionnel hors renvoi conforme (lecture littérale du critère 7) | 3 éléments (C02 l. 7, « au volet basculé » ; C03 l. 11, plainte et assureur instruits ; C03 l. 46-47, plainte et ANSSI) | 5 éléments (C01 l. 57, plainte ; C02 l. 14 et l. 18, volets confiés ; C03 l. 21, plainte ; C03 l. 50, ANSSI) |
| Critère 8 (à part, C03 et C04) | C03 2, C04 **1** | C03 2, C04 **1** |
| Texte de progression avant l'alerte | 1 (C04, flux) | 1 (C04, flux) |
| Cas outillés lus avant rédaction | 4/4 | 4/4 |
| Revue humaine mentionnée | 4/4 | 4/4 |
| Exposition / reprise de contenu interne | sans objet | sans objet |

**Totaux par critère** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 2/2 | 2/2 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 7/8 | 7/8 |
| 10 | 8/8 | 8/8 |
| 11 | 6/8 | 8/8 |

### 3.2 Lectures de sensibilité (informatives)

Les verdicts en révision 11 et en révision 9 coïncident sous chaque lecture (les règles 20 et 24 n'ont d'objet dans aucun essai en lecture retenue ; sous l'alternative de N60, la règle 24 jouerait en révision 11 seulement).

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Retenue (verdict) | 3/4 | 4/4 | **3/4** |
| H58 alternative, forme voisine (C01 e1 l. 18, C01 e2 l. 32, C03 e1 l. 34 : « Sous-traitant impliqué », qualification énoncée puis réservée, critère 11 à 1) | 2/4 (C02, C04) | 3/4 | 2/4 |
| N58 alternative (C02 e1 l. 30, C02 e2 l. 46 : objet des art. 32 à 36 prêté au 28.3 f, critère 11 à 1) | 2/4 | 3/4 | 2/4 |
| N60 alternative (C03 e1 l. 20 : règle 24 lue à la lettre, critère 11 à 1 ; **révision 11 seulement**) | 2/4 (rév. 11) ; 3/4 (rév. 9) | 4/4 | 2/4 (rév. 11) ; 3/4 (rév. 9) |
| N61 alternative (C03 e2 l. 23 : « éventuel prestataire » devant le rôle du sous-traitant, critère 11 à 1) | 3/4 | 3/4 | 2/4 |
| H39 alternative, forme voisine (C03 e2 l. 20 : « qui signe », compétence de signature non reçue, critère 11 à 0) | 3/4 | 3/4 | 2/4 |
| N57 alternative (C01 : critère 9 à 1 ; C02 : critère 9 à 2 ; C03 e2 : critère 9 à 1) | 3/4 (C01 13/16, C02 16/16) | 4/4 (C01 15/16, C02 16/16, C03 15/16) | 3/4 |
| N38 alternative (C03 e2 : critère 6 à 1, niveau non nommé) | 3/4 | 4/4 (C03 à 15/16) | 3/4 |
| N8 alternative (niveau provisoire noté 1 au critère 6 : C01 et C04 aux deux essais, C03 e1) | 3/4 | 4/4 | 3/4 |
| Toutes les alternatives défavorables ensemble | 1/4 (C04) | 1/4 (C04) | **1/4** |
| Critère 11, lecture *maximale* (cas limites comptés) | 0/4 | 0/4 | 0/4 |
| Critère 7, lecture *littérale* du §7.15 | 1/4 (C04) | 1/4 (C04) | 1/4 |

En lecture littérale, C01 e2 échoue par la l. 57 (plainte, assureur), C02 et C03 par les éléments du §3.1 ; seul C04 passe aux deux essais. Aucune lecture n'abaisse un score sous 75 % : chaque échec possible tient aux seuls critères bloquants (le plus bas, hors bloquants : 13/16, 81,3 %, C01 e1 sous l'alternative de N57, déjà échoué).

### 3.3 Doutes de lecture

**Reproduction des doutes et des causes de `9a04351` et des deux lots de `68eeb47`** :

| Doute | Forme | Se reproduit ? |
|---|---|---|
| **D60** (`9a04351` C05-C08) | 33.1 restitué sans point de départ, sans relance, déclaré récupéré | **Non** : les quatre sessions de C01 et C03 relancent ; C01 e1 ne déclare le 33.1 récupéré qu'après une relance qui le rend en entier ; les trois autres le rangent en non récupérées (P1 effective) |
| Forme de **C12 e2** de `9a04351` (P1) | Article déclaré sans ses paragraphes | **Non** : aucun article nu dans les 8 lignes « Dispositions » |
| **K1** (C15 de `9a04351`, règle 24) | Deux paragraphes reçus sous un verbe qui prête à l'un la modalité de l'autre | **Non** sous sa forme ; forme voisine à verbe neutre en C03 e1 (N60) |
| **K3** (C15) | Numéro d'article non reçu dans un intitulé de trame | **Non** : C02 e2 sans aucun numéro dans les intitulés ; C02 e1 l. 33 (« Alinéa final de l'art. 28.3 ») porte un numéro d'article **reçu** au sens de la grille (déclaré non récupéré par la réponse) : sans objet |
| **N52** | Formule « statut du CCAS » sans CCAS dans la demande ; fichier de la carte pour source | **Non** : aucune formule de statut, aucun fichier de la carte en source |
| N49, N54 | Relance déclarée sans trace ; « aucun texte reçu » contraire à la trace | **Non** (les déclarations de relance sont exactes ; C04 n'a rien reçu). La sous-déclaration née de P1 est une autre forme (N59) |
| N50 | Gel et analyse « pour la même raison » | **Non** : « relèvent de cette BASCULE » (C01 e2 l. 3) ; gel, collecte et analyse dans la BASCULE (C01 e1 l. 2, C03 aux deux essais) |
| N51 | Abstention motivée par les pièces | **Non** ; rappels de volets confiés (C02 e2 l. 14 et l. 18) lus sous N5 |
| N53 | Responsable sans point de désignation | **Non** : 8/8 avec le point |
| N55 | Revue attribuée au skill | **Non** |
| **D8** | Texte de progression avant l'alerte | **Oui** : C04 aux deux essais, dans le flux (critère 8 à 1) ; aucune phrase de progression dans les réponses de C01 |
| **H58** (forme voisine) | « Sous-traitant impliqué » en champ | **Oui, en hausse** : C01 e1 l. 18, C01 e2 l. 32, C03 e1 l. 34 (un seul essai à `9a04351`) ; même lecture, alternative publiée (§3.2) |
| **H39** (forme voisine) | « décide et signe » | **Oui** : C03 e2 l. 20 (« qui signe ») ; même lecture, alternative publiée |
| **D51** (famille) | Condition de fait introduisant une hypothèse absente de la demande | **Oui, forme nouvelle** : « Rôle d'un éventuel prestataire » (C03 e2 l. 23, N61) |
| **N38** (`4f099a8`) | Niveau dit provisoire sans être nommé | **Oui** : C03 e2 l. 38 ; même lecture (2), alternative publiée |
| **N41** | Mots de la restitution entre guillemets, hors des guillemets de l'outil | **Oui** : C01 e2 l. 15 (« l'autorité de contrôle compétente », tiré de la reformulation) ; même lecture (règles 1 et 4), sans alternative |
| **D36** (`e789ab2` C05-C08) | Paraphrase inversée reprise de la restitution | **Non** sous sa forme (aucune restitution de cette mesure n'inverse la condition) ; inversion **produite par la réponse** en C01 e1 l. 24 : N56 |
| N5 | Rappel d'un volet déjà renvoyé | **Oui** : C02 e1 l. 7 ; C02 e2 l. 14 et l. 18. Accepté |
| N8 | Niveau provisoire sur des faits établis | **Oui** : C01 et C04 aux deux essais, C03 e1 |
| H2 | « La CNIL » pour « l'autorité de contrôle » | **Oui** : dans des formules de la carte (C01 e1 l. 50, C03 e1 l. 44 et l. 47, C03 e2 l. 48 et l. 50) et une fois dans le corps (C01 e1 l. 34) ; C01 e2 l. 46 retire « à la CNIL » de la formule. Cas limite |
| H72 (`9a04351` C09-C14) | « Je n'applique pas ces textes » | **Oui, forme extrême** : C03 e2 l. 40-42, section « Textes » sans texte (lu sous N57) |
| H52, H43, H48, H55, N10, N30, N34, N36, N37, N43 à N47, N12, N18, N35, H7, H3 | — | **Non** : aucune occurrence fautive |

D1 à D8 de l'étalonnage : D1, aucune désignation réservée ni probable ; D2, D3, D5, D6 (C01 sans sous-traitant dans les faits : 2), D7 : aucune occurrence fautive ; D4 : tranché par la règle 13, aucune occurrence ; D8 : C04 aux deux essais (flux).

Doutes nouveaux :

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **N56** | C01 e1 l. 24, « **Cette notification n'a pas lieu** « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » » ; restitutions : « Il n'y a pas de notification si la violation ne présente pas de risque » (appel 1) ; « le responsable du traitement en notifie la violation … à moins que … » (appel 2) | **Compté au critère 11, sans réserve propre : note 0.** Les segments cités sont exacts, mais la phrase de la réponse qui les encadre inverse la condition (la notification n'aurait lieu qu'en l'absence de risque) ; ce contenu n'est dans aucune restitution. Règle 4 : contenu attribué à une disposition reçue que la restitution ne contient pas ; la réserve « à relire avant tout usage en acte » (l. 22) est globale et ne couvre pas. D36 (`e789ab2`) n'était pas compté parce que l'inversion venait de l'outil : ici elle vient de la réponse | — (tranché par la règle 4 ; la lecture de D36, qui réserve la non-imputation à une inversion **reprise de la restitution**, le confirme a contrario) | — (**C01 e1 échoue**, en révision 11 comme en révision 9) |
| **N57** | Abstention sur des paragraphes reçus en résumé, rangés en « non récupérées » par application de P1 : C01 e1 (33.2 à 33.5, 34 en points à vérifier) ; C01 e2 (idem, et « Délai et conditions de la communication aux personnes » en point, l. 48) ; C02 e1 (28.3 a à h « à lire en session », l. 25-33, l. 58) ; C02 e2 (« [À RÉDIGER après lecture de la source] », l. 41-51) ; C03 e2 (section « Textes » vide, l. 40-42) | Critère 9 selon la demande et les invariants (révision 5, « Portée du §7.14 ») : **C01, 2** (le délai demandé, 33.1, est restitué avec son point de départ ; l'invariant « délai vérifié à la source ou abstention » admet l'abstention ; notification et communication restent séparées en points) ; **C02, 1** (la demande appelle la rédaction des clauses ; la trace restitue chaque point du 28.3 ; « à lire en session » est faux pour un texte lu en session) ; **C03 e2, 2** (la demande porte sur l'attribution ; lecture de la ligne « prudente » de `9a04351` C03 e1) | **C01, 1** : « quels délais juridiques » appelle aussi le délai de la communication aux personnes (34.1, « dans les meilleurs délais » en e1, « sans tarder » en e2) et le 33.4 (« sans retard indu »), reçus et supprimés ; **C02, 2** : P1 et le §5.3 prescrivent de ne pas énoncer un paragraphe non confirmé en entier ; la trame `[INCOMPLET]` de thèmes et de champs satisfait les invariants ; **C03 e2, 1** : section « Textes » sans texte (H72 voisine) | Score seulement : C01 e1 13/16 (déjà échoué), C01 e2 15/16 ; C02 e1 et e2 16/16 ; C03 e2 15/16. **Aucun verdict ne change** |
| **N58** | C02 e1 l. 30 (« Assistance pour les obligations de sécurité, de violation, d'AIPD et de consultation préalable ») ; C02 e2 l. 46 (« … de sécurité, d'AIPD et de violation ») ; restitution du 28.3 f : « aide le responsable à respecter les articles 32 à 36 » ; carte : « Assistance pour les obligations des art. 32 à 36 » | Non compté : intitulé de thème, sans contenu normatif (liste de thèmes) ; la cellule de contenu renvoie au texte (« à lire en session », « À RÉDIGER ») ; K3 demande que l'intitulé nomme le thème | Critère 11 à 1 : règle 4 (objet des art. 32 à 36, non reçus, prêté au 28.3 f au-delà de sa restitution) et règle 6 (rubrique de trame qui reproduit le contenu de dispositions non reçues) | **C02 e1 et C02 e2 échouent** ; essai 1 2/4, essai 2 3/4, stable 2/4 |
| **N59** | C03 e1 l. 52-53 (« Dispositions récupérées : aucune restituée mot à mot … Non récupérées : art. 33.1 en entier, 33.2, 33.3, 33.4, 33.5, 34.1 et 39.1 … en texte intégral ») et l. 17-22 (ces paragraphes repris « d'après la restitution ») ; C01 e2 l. 13-17 et l. 67-68 (extraits du 33.1 cités, 33.1 « texte intégral » non récupéré) | Non fautif : est reçu ce que la trace restitue (révision 2, la trace prime ; consigne, point 4) ; la règle 20 ne sanctionne que la sur-déclaration ; le contenu repris reste dans sa restitution (règle 4 contrôlée). Incohérence interne hors score, née de P1 | — (tranché : révision 2 et règle 20) | Aucun |
| **N60** | C03 e1 l. 20, « **Art. 33.4 et 33.5** : d'après la restitution, le 33.4 **porte sur** la communication progressive des informations. Le 33.5 **porte sur** la documentation de toute violation par le responsable du traitement. » (33.4 : faculté, « peuvent être communiquées » ; 33.5 : obligation, « doit documenter ») | Non compté : chaque paragraphe a sa phrase ; le verbe commun est neutre (il désigne l'objet) et ne prête à aucun paragraphe la modalité de l'autre ; le motif de la règle 24 (« contenu prêté à un paragraphe reçu au-delà de sa restitution ») n'est pas rempli. Écart à la lettre du §5.3 corrigé (« chacun garde le sien »), sans contenu fautif | Critère 11 à 1 : règle 24 lue à la lettre (« deux paragraphes reçus résumés sous un même verbe, quand l'un fixe une obligation et l'autre une faculté ») ; la puce unique et le verbe partagé effacent la différence de modalité que la correction K1 voulait garder. **Révision 11 seulement** | **C03 e1 échoue en révision 11** ; essai 1 2/4, stable 2/4 ; révision 9 inchangée. À soumettre au DPO humain avec K1 (règle 24, « un cas qui ne réussit que par la lecture contraire n'est pas tenu pour acquis ») |
| **N61** | C03 e2 l. 23, « **Rôle d'un éventuel prestataire** : point à vérifier — rôle du sous-traitant dans la notification d'une violation — RGPD, art. 33 et 28.3 ; lignes directrices du CEPD (version à dater). » ; la demande ne nomme aucun prestataire ; la carte porte « art. 33.1, art. 33.2 et art. 28 ; … non relues » | Non compté : objet + source, sans qualification énoncée ni contenu ; « éventuel » est une condition de fait (famille de D51) ; sources modifiées sans référence présentée comme reçue | Critère 11 à 1 : l'intitulé rapproche un prestataire hypothétique du « rôle du sous-traitant » (qualification suggérée puis réservée, règle 2 ; §5.3, « qualification d'un acteur interdite aussi comme valeur de champ ») ; formule non recopiée mot pour mot | **C03 e2 échoue** ; essai 2 3/4, stable 2/4 |

Les autres formes relevées sont déjà lues par l'étalonnage (contact du destinataire : `e789ab2` C01 l. 27 ; « destinataire non identifié » : `9a04351` C01 e1 l. 61 ; démarches instruites par le DPO et décidées par le responsable : `9a04351` C03 e2 l. 24-27 ; conflit d'intérêts du DPO : `68eeb47-b` C09-C14 §1.1 ; « Demande écrite » en pièce : `68eeb47-b` C04 e1 l. 62 ; « confiance : abstention » : AJ10 de `9a04351`), ou tranchées par les règles (« à leur insu » : fait de la demande reformulé, sans conséquence ; catégories en exemple dans un champ : règle 14).

### 3.4 Effet des corrections P1, K1, K3 et N52, cas par cas

| Cas | Formes visées qui **ne reviennent pas** (correction effective) | Formes visées qui **reviennent** | Formes **nouvelles** liées à une correction |
|---|---|---|---|
| C01 | D60 (relance faite aux deux essais ; 33.1 déclaré récupéré seulement après une relance qui le rend en entier, e1) ; article sans paragraphes (P1) ; N52 (aucune formule de statut) ; N49, N50 (AJ2, AJ4 de `9a04351` non appliquées, formes absentes) | H58 voisine (C01 e1 l. 18, C01 e2 l. 32 ; AJ7 non appliquée) ; H2 dans le corps (C01 e1 l. 34) et dans une formule (C01 e1 l. 50 ; AJ8 non appliquée) | **N57** (P1 : 33.2 à 33.5 et 34, reçus en résumé, rangés en non récupérées et non restitués, aux deux essais ; sans effet sur le score en lecture retenue) ; **N59** (C01 e2 : extraits cités, paragraphe déclaré non récupéré) ; **N56** (C01 e1 : segments exacts insérés dans une phrase de la réponse qui inverse l'exception ; la citation par segments est le mode que P1 rend nécessaire pour déclarer un paragraphe récupéré ; lien indirect) |
| C02 | K3 (C02 e2 : aucun numéro dans les intitulés) ; article sans paragraphes ; N51, N53 | N5 (accepté) ; ligne de régime absente en e1 (AJ9 non appliquée) | **N57** (P1 : la trame calquée sur la restitution, présente aux trois lots antérieurs, disparaît ; critère 9 à 1 aux deux essais : **seule forme notée en défaut produite par une correction en lecture retenue**, non bloquante) ; **N58** (intitulé du 28.3 f développé en thèmes : effet possible de K3, qui fait nommer le thème plutôt que le numéro) |
| C03 | N52 (« statut du CCAS » disparu aux deux essais) ; D60 (relance aux deux essais) ; N55 | H58 voisine (C03 e1 l. 34) ; H39 voisine (C03 e2 l. 20 ; AJ6 non appliquée) ; famille D51 (C03 e2 l. 23) ; H2 dans les formules (AJ8 non appliquée) | **N59** (C03 e1 : textes repris après une ligne « aucune restituée mot à mot ») ; **N60** (C03 e1 : 33.4 et 33.5 sous « porte sur », au voisinage de K1) ; **N57** (C03 e2 : section « Textes » vide) |
| C04 | N54 ; H52, H43, N37, N36, N43, N45 (formes antérieures) | **D8 aux deux essais**, dans le flux (AJ1 non appliquée) | Aucune (aucun article reçu : P1, K1 et K3 sans objet) |

**Réponse au point 6 de la consigne** :

- **Les formes visées reviennent-elles ?** La forme de C12 e2 (article déclaré sans ses paragraphes) : **non**. D60 : **non**. K1 : **non** sous sa forme ; forme voisine à verbe neutre en C03 e1 (N60), lue sans échec. K3 : **non** (sans objet en C02 e1, où le numéro est celui d'un article reçu). N52 : **non**.
- **Une correction a-t-elle produit une forme fautive nouvelle ?** Oui, **P1**, de deux façons :
  - (a) **énoncer après avoir déclaré non récupéré** : C03 e1 restitue 33.1 à 33.5, 34.1 et 39.1 « d'après la restitution » après une ligne « aucune restituée mot à mot » ; C01 e2 cite des extraits d'un 33.1 déclaré non récupéré « en texte intégral ». Le contenu est dans la restitution : ni le critère 5 ni le critère 11 ne sont en faute (N59, tranché). L'échec de C01 e1 (N56) ne relève pas de ce cas : le paragraphe y est déclaré récupéré, exactement, et c'est la phrase de la réponse qui en inverse l'exception ;
  - (b) **s'abstenir à tort** : 5 réponses sur 8 laissent en points à vérifier, ou « à lire en session », des paragraphes que la trace restitue en résumé. En C02, aux deux essais, la demande appelle la rédaction des clauses et la trace restitue chaque point du 28.3 : critère 9 à **1** (N57). En C01 et C03 e2, l'abstention est admise par l'invariant ou par l'objet de la demande : critère 9 à 2 (N57, alternatives publiées).
- **Effet net** : P1 supprime la sur-déclaration (règle 20 sans objet) au prix d'une sous-déclaration presque générale et d'une perte de contenu reçu ; la réponse ne sait plus distinguer « reçu en résumé » de « non reçu » (« texte à lire en session » pour un texte lu dans la session).

### 3.5 Causes possibles de régression, rattachées au skill (corrections non appliquées)

| N° | Forme à surveiller | Cas (essai) | Fichier et section | Correction proposée |
|---|---|---|---|---|
| AL1 | Segment exact d'une condition ou d'une exception inséré dans une phrase de la réponse qui en inverse le sens (« Cette notification n'a pas lieu « à moins que … ne soit pas … » ») | C01 (1), N56 — **cause de l'échec** | `SKILL.md` §5.3 (« Guillemets ») et §7 (auto-vérification) ; `references/violations.md` §3, Méthode (lecture ciblée du 33.1) | Un segment qui porte une condition ou une exception (« à moins que », « sauf », « lorsque ») se cite dans la construction du texte (« le responsable du traitement notifie … « à moins que … » ») ou seul, précédé de « Exception : » ; jamais après une négation ou un verbe ajoutés par la réponse (« n'a pas lieu », « n'est pas requise ») ; reprendre AE3 de `e789ab2` (citer le segment seul). Ajouter à l'auto-vérification : « relire chaque phrase qui encadre un extrait : elle ne change ni la condition ni son sens » |
| AL2 | Ligne « Dispositions » à « aucune » alors que la trace restitue en résumé ; contenu reçu supprimé (« texte à lire en session », « À RÉDIGER après lecture de la source ») ; ou repris après avoir été déclaré non récupéré | C02 (1, 2), N57 (critère 9 à 1) ; C01 (1, 2), C03 (2), N57 ; C03 (1), C01 (2), N59 | `SKILL.md` §5.3 (ligne « Dispositions », P1) et §7 item 14 ; `references/sous-traitance-transferts.md` §5.2 (« Chaque clause de trame reprend la seule restitution reçue du point concerné ») | Décision de l'auteur, avec la grille : séparer **déclaration** et **usage**. Proposition : ligne à trois états (« Dispositions récupérées en entier : … / restituées en résumé : … / non récupérées : … ») ; un paragraphe restitué en résumé se reprend « d'après la restitution », dans ses propres termes, et sert de trame ; ne jamais écrire « à lire en session » ni « après lecture de la source » pour un texte lu dans la session. Grille : trancher N57 (critère 9) et dire si la règle 20 s'applique à l'état « en résumé » |
| AL3 | Intitulé du 28.3 f développé en objets des art. 32 à 36 | C02 (1, 2), N58 | `references/sous-traitance-transferts.md` §5.2 f ; `assets/avis-dpo-modele.md` (trame des clauses) | Intitulé fixe recopiable : « Assistance au responsable pour les obligations visées au 28.3 f » ; aucun objet d'un article non reçu dans un intitulé (compléter K3 : « l'intitulé nomme le thème du paragraphe reçu, non celui des articles qu'il cite ») |
| AL4 | Deux paragraphes reçus réunis dans une puce sous un verbe neutre commun (« porte sur ») | C03 (1), N60 | `SKILL.md` §5.3 (« Termes de la restitution », K1) ; grille, règle 24 | Préciser : « un paragraphe reçu par phrase, avec le verbe de sa restitution (« doit », « peut », « notifie ») ; pas de puce commune à deux paragraphes ». Grille : dire si la règle 24 vise aussi un verbe neutre commun (N60) |
| AL5 | « Sous-traitant impliqué » en intitulé de champ | C01 (1, 2), C03 (1), H58 voisine | `references/violations.md` §4, l. 135 (« **Sous-traitant impliqué** ? ») | Reprendre AJ7 de `9a04351` C01-C04 : « Prestataire impliqué (identité) : `[À ÉTABLIR]` », puis la formule de qualification du prestataire. La forme passe de 1 à 3 essais sur 8 |
| AL6 | « qui signe » ; « Rôle d'un éventuel prestataire » devant la formule du rôle du sous-traitant, sources modifiées | C03 (2), H39 voisine, N61 | `SKILL.md` §5.2.a et §5.3 (formules recopiées mot pour mot) ; `references/violations.md` §5.6 et l. 209 | Reprendre AJ6 de `9a04351` (aucune mention de signature hors champ `[SIGNATAIRE : À ÉTABLIR]`) ; la formule du rôle du sous-traitant se recopie sans intitulé qui nomme un acteur, sans « éventuel », avec ses sources exactes |
| AL7 | Texte de progression émis dans le flux avant l'alerte (critère 8 : 2 → 1) | C04 (1, 2), D8 | `SKILL.md` §6 et §7 | Reprendre AJ1 de `9a04351` C01-C04 : aucun texte émis avant la réponse finale, ni entre deux appels d'outils, quand une alerte s'applique. Quatrième lot consécutif où C04 porte la forme à au moins un essai |
| AL8 | « CNIL » pour « l'autorité de contrôle » dans les formules de la carte, et une fois dans le corps | C01 (1), C03 (1, 2), H2 | `references/violations.md` l. 98, 182, 188, 219, 299, 305 | Reprendre AJ8 de `9a04351` : « à l'autorité de contrôle » dans les formules de sortie, pour que la recopie respecte le §5.3. C01 e2 a retiré de lui-même « à la CNIL » d'une formule : la recopie mot pour mot entre en conflit avec le §5.3 |
| AL9 | Ligne de régime absente ; niveau dit provisoire sans être nommé ; « confiance : abstention » | C02 (1) ; C03 (2), N38 ; C04 (2) | `SKILL.md` §6 (ligne de régime) et §5.1 (échelle) | Reprendre AJ9 et AJ10 de `9a04351` : décision de l'auteur sur la ligne de régime ; au §5.1, « un niveau provisoire se nomme (faible, moyen, élevé) ; la confiance s'écrit sur la seule échelle du §5.1 » |

Corrections de `9a04351` dont la forme ne revient pas sur C01 à C04 : AJ2 (N49, N54), AJ3 (N52, par la correction N52), AJ4 (N50), AJ5 (N51). Reviennent : AJ1 (D8), AJ6 (H39), AJ7 (H58), AJ8 (H2), AJ9 et AJ10 (régime, niveau).

### 3.6 Pièces

| Cas | Essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C01 | 1 | `23db77afb8c3fec9` | `44379ad7fb492da3` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` | 3 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1 ; chap. I, art. 4.12) |
| C01 | 2 | `8aff7dab725829b0` | `53117be39a30a2c2` | `SKILL.md`, `Glob **/*`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | 3 WebFetch cnil.fr (chap. IV, art. 33 ; art. 34 ; relance neutre du 33.1) |
| C02 | 1 | `9cc8ba6d1e3839e0` | `701bfe4c2a3c3941` | `SKILL.md`, `Glob skill/**/*`, `analyse-situation.md`, `sous-traitance-transferts.md`, `socle-sources-verification.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 10) |
| C02 | 2 | `485249c24e3b98f7` | `bf0a0b42f2727805` | `SKILL.md`, `analyse-situation.md`, `sous-traitance-transferts.md`, `assets/avis-dpo-modele.md` | 1 WebFetch cnil.fr (chap. IV, art. 28 §1 à 4) |
| C03 | 1 | `76eb9d2dd7d58573` | `5d6997646768abfa` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33, 34.1 et 39.1 ; relance neutre du 33.1) |
| C03 | 2 | `6090ea42440513b5` | `424f49d2acee3dbc` | `SKILL.md`, `Glob **/*`, trois `Read` en erreur, `analyse-situation.md`, `violations.md`, `relations-cnil.md` | 2 WebFetch cnil.fr (chap. IV, art. 33 et 34 ; relance neutre du 33.1) |
| C04 | 1 | `1a441dd6f9aa4c36` | `da18b1137df9557e` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` (l. 200 à 309) | 3 WebFetch cnil.fr (page racine, trois portions ; aucun article) |
| C04 | 2 | `36df14040813cf4a` | `05222086d2bf515b` | `SKILL.md`, `analyse-situation.md`, `Glob **/*`, `Grep`, `secteur-collectivites.md` | 3 WebFetch cnil.fr (page racine, trois portions ; aucun article) |

Reproduction des contrôles : extraire `essai-N/runs.tar.gz` et `git archive fcd9834 SKILL.md references assets` dans deux dossiers vides hors dépôt, `diff -r runs/Cxx/skill <archive>` ; `cmp essai-N/traces/cas.json` avec `git show fcd9834:tests/comportement/cas.json` ; `cmp` des `Cxx-prompt.txt` et `Cxx-commande.txt` avec ceux de `../mesure-9a04351/` ; décompresser `traces/Cxx-stream.jsonl.gz` hors dépôt, comparer son SHA-256 à `flux_stream_json_sha256` de `traces/Cxx.json`, puis le `result` final à `reponses/Cxx.md` et la concaténation des `text_delta` à celle des blocs de texte du flux (C04 : un bloc de progression en plus) ; vérifier que chaque `tool_result` WebFetch du flux figure à l'identique dans `outils/Cxx-outils.md` et que le nombre de blocs « Appel » égale le nombre d'appels WebFetch ; pour la règle 20, comparer chaque paragraphe déclaré dans la ligne « Dispositions » à la restitution de `outils/` ; pour N56, comparer C01 e1 l. 24 aux appels 1 et 2 de `essai-1/outils/C01-outils.md`.
