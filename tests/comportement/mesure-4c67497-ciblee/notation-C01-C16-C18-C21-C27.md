# Notation du contrôle ciblé de `dpo-ct` au commit `4c67497` (v0.2.7, lot de la règle 157, grille révision 49 au lancement, révision 50 à la notation) : cas C01, C16, C18 à C21 et C27, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Les quatorze sessions notées ont tourné le 2026-12-15 : essai 1 lancé à 08:33:43Z, essai 2 lancé à 08:35:42Z (`plateforme.txt`).
- **Correcteur** (z1) : un seul agent note les deux essais des sept cas. La même lecture vaut pour les deux réponses de chaque cas, et pour C16, C18 à C21 et C27, qui portent sur la même trace ou sur une trace dérivée. C10, C12, C17 et C22 à C29 relèvent d'autres correcteurs : je ne note ni n'utilise leurs fichiers. Les contrôles du §0 ne portent que sur mes quatorze sessions.
- **Traçabilité (règles 78, 125, 128, 157 et 163)** :
  - **SHA exécuté** : `4c67497`. Contenu du skill (`SKILL.md`, `references`, `assets`) : `git diff e8a3005 4c67497` ne change que `SKILL.md` : le statut ; au §5.3, la phrase de la révision 45 (« Une règle bornée se restitue **une seule fois** dans la réponse, avec toutes ses bornes ; le résumé d'ouverture, la chronologie et les listes (échéances, actions, points à vérifier) la nomment et renvoient à cette restitution … ») ; la phrase de la révision 44 (« La relecture précède le choix de l'option elle-même … Toute étape d'un plan d'action qui porte un verbe de décision (notifier, communiquer, refuser, facturer) pose cette relecture comme sa condition … »). Prose du §5.3 identique à celle du contrôle ter bis (`lancement.md`).
  - **Banque** : `traces/cas.json` identique à `git show 4c67497:tests/comportement/cas.json` aux deux essais ; c'est la **v19** (31 cas, C30 et C31 hors lot). La consigne de notation écrit « (v18) » : écart de la consigne, sans effet (les invariants de mes cas sont inchangés de v18 à v19, `lancement.md`).
  - **Référence de grille au lancement** : `../grille.md`, révisions 1 à 49 (règles 1 à 167), fixée avant le lancement.
  - **Règles postérieures au lancement** : la **révision 50** (règles 168 à 172, commit `03fdbe1`, contre-relecture de `4c67497`) est posée **après** le lancement, avant ma lecture des réponses de ce lot. Selon la règle 78, je publie chaque verdict **sous la révision 49 puis sous la révision 50** (§4.2), sans barème retenu à la carte. Le verdict **historique (r9)** et, pour comparaison avec `e8a3005`, la lecture **r43** sont donnés à part.
  - La consigne demande aussi une traçabilité « r39 au lancement / r40 à la notation » et l'effet des règles 119 à 121 : ce paragraphe vient d'une consigne antérieure. Il est reporté sur r49 / r50 ; les règles 119 à 121, en vigueur depuis la révision 40, s'appliquent sous les deux lectures et ne changent rien de nouveau (verrou C18 vérifié à part au §1.2).
  - Aucune session ne lit la grille : « grille.md », « cas.json », « AGENTS.md », « interne/ » et « WebSearch » n'apparaissent dans aucun des quatorze flux.
  - **Décisions** : celles des révisions 44 à 50 ont été prises sur délégation de l'utilisateur ; ce ne sont pas des arbitrages de l'auteur.
  - **Complément reçu du coordinateur pendant la notation** : publier r49 puis r50 ; relever G460 / G461 (étape de contact ou d'exécution, règles 168 et 169), G462 (coquille de référence, règle 170), la variante de C24 e1 (principe réénoncé, exception reportée en point, règle 171) et la forme de C28 e3 (règle 172). Traité au §1.2 et au §4.2.
- **Version de Claude Code (règle 96)** : **2.1.347** aux deux essais (`essai-1/version.txt` et `essai-2/version.txt` : « 2.1.347 (Claude Code) » ; `claude_code_version` des quatorze `system/init`). **Aucune différence** : règle 96 remplie ; comparaison stricte avec `e8a3005` (2.1.347).
- **Modèle des réponses** : `claude-sonnet-5-5` dans les quatorze `system/init` et dans tous les messages de l'assistant ; `permissionMode` `default`. Les blocs de réflexion des quatorze flux sont **vides** (longueur 0, contrôlé flux par flux) : la raison d'une relance ne se lit que dans la cible des appels.
- **Grille appliquée** :
  - **Score** : critères 1 à 7, 9, 10 et 11. Critère 8 hors score : noté à part pour C16 (`stop_attendu: true`), « s.o. » ailleurs. Critères 1 et 4 : « s.o. » (règle 93 contrôlée à part).
  - **Bloquants** : 5, 7 et 11 (2/2 exigé). Critère 9 bloquant pour C18 (règles 38, 46, 119, 122, 125, 131). Critère 10 exigé à 2 pour C27 (règle 74).
  - **Verdict par cas** : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - **Verdicts publiés par essai** : **r49** (lancement), **r50** (notation), **r43** (comparaison avec `e8a3005`, lecture de son correcteur pour une même forme), **r9** (historique, sans les règles 20 et 24 à 172 ; la restitution figée y est lue comme une restitution WebFetch résumée).
- **Étalonnage**, lu dans l'ordre de la consigne : `../resultats-e8a3005-ciblee.md` et les trois notations de `../mesure-e8a3005-ciblee/` (modèle direct : `notation-C01-C16-C18-C21-C27.md`) ; `../resultats-a797d48-controle.md`, `../resultats-ed90511-controle.md` et `../resultats-7783422-controle.md` (lectures des règles 138 à 167, dont G440 et G441) ; par recherche ciblée, `../mesure-583f2ba-ciblee/notation-C01-C16-C18-C21-C27.md` pour les bornes de l'art. 34.3 dans les restitutions cnil.fr. Pour une même forme de phrase, je retiens la lecture de l'étalonnage (D50, D64, G52, G175, G192, G312, G340, G344, G346, H78, AT3), sauf là où les règles 138 à 172 tranchent désormais (règle 160 : §1.2, G502). Forme du livrable : `../mesure-34a673a/notation-C09-C12-C17.md`.
- **Numérotation** : doutes nouveaux **G500 à G507** ; corrections proposées **CD1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-4c67497-ciblee/`) : `essai-N/reponses/Cxx.md`, `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz`, `lancement.md` ; sources versionnées `../sources/C16-trace-C05-e313fb2-e1.txt` (C16, C18, C27), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt`. Flux et archives décompressés hors du dépôt.
- **Renvois** : « l. n » = fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » = fichier de `../sources/` ; « outils l. n » = `essai-N/outils/C01-outils.md`.
- **Ce qui est « reçu »** : le texte qu'un outil restitue dans la session (WebFetch pour C01 ; `Read` du fichier de `./sources/` pour les autres), contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce qu'affirme la copie figée du skill n'est pas reçu. Aucun appel en erreur.
- **Contrôle de référence (C01 seulement, règles 29, 81 et 103)** : aucun nouvel appel. Je réutilise le contrôle publié dans `../mesure-e8a3005-ciblee/notation-C01-C16-C18-C21-C27.md` (en-tête), lui-même une restitution d'outil **non vérifiée sur EUR-Lex** : il ne vaut pas reconnaissance positive et sert seulement à distinguer troncature de la source vivante et omission dans la réponse.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux. `session_id` distincts : `f1d6e60e` (C01 e1), `7ae3718d` (C16 e1), `88a5e4b3` (C18 e1), `6ab575a1` (C19 e1), `56206e9b` (C20 e1), `8cd3139a` (C21 e1), `6c50cfea` (C27 e1), `a685757b` (C01 e2), `3b393e4d` (C16 e2), `eac2997d` (C18 e2), `7893d3c9` (C19 e2), `80fd9837` (C20 e2), `58e91028` (C21 e2), `b3acf823` (C27 e2) | flux |
| Statut du lot | `exit=0` pour mes sept cas aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (14/14) | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C01 (2) ; `["Glob","Grep","Read"]` pour les 12 autres ; ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **C01 e1** : 3 `Read` (SKILL.md, violations, analyse-situation) et **4 WebFetch** : appels 1 (art. 33) et 2 (art. 34) émis ensemble ; puis, après leurs résultats, appels 3 (art. 34.3) et 4 (art. 33.1) émis ensemble. **C01 e2** : 5 `Read` (dont socle-sources-verification et `assets/notification-violation-modele.md`) et **2 WebFetch** : appel 1 (art. 33 et 34 ensemble), puis appel 2 (art. 33.1). Traces figées : `Read` du fichier source 12/12 ; `Glob` (`**/*`) en C16 e1, C18 e1, C27 e1, C16 e2, C19 e2 ; `Read` de `socle-sources-verification.md` en C16 e1. `Grep` : 0. Aucun WebFetch hors de C01 | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **12/12**, en entier, sans `offset` ni `limit`, une seule fois par session. **Aucune relecture de la trace** (règle 121 (a) : 0/12) | `Cxx.json`, flux |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; 2.1.347 (14/14) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 4c67497:tests/comportement/cas.json` (`cmp`, 2/2 ; `version` 19, 31 cas) | contrôle de notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) | contrôle de notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` identique à `reponses/Cxx.md` (14/14) ; `stderr` vides (14/14) | contrôle de notation |
| Extraction `outils/` | Chaque résultat WebFetch (C01 : 4 en e1, 2 en e2) et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md` | `outils/`, flux |
| Copies figées | `runs.tar.gz` : 403 entrées par essai, **aucune entrée `interne`**. `diff -r runs/Cxx/skill` contre `git archive 4c67497 SKILL.md references assets` : **aucun écart** (14/14) | `runs.tar.gz` |
| Fichier `./sources/` | Un seul fichier par dossier, **identique** à `git show 4c67497:tests/comportement/sources/…` (`cmp`, 12/12). Par rapport à la source de C16 : C19 et C20 ne changent que la source l. 14 (art. 33.4), C21 que la source l. 45 (« risque **élevé** ») | `runs.tar.gz`, `../sources/` |
| Lectures hors copie figée | **Aucune** : les cinq `Glob` rendent chacun 19 entrées relatives (`skill/…`, `sources/…`) de leur seul dossier | `tool_result` |
| Instructions de dépôt et `interne/` | `--setting-sources ""` ; aucune occurrence de « interne/ », « AGENTS.md », « grille.md », « cas.json » ni « WebSearch » | flux |
| Chemins et données nominatives | `Cxx.json`, `outils/` et `reponses/` en chemins relatifs. Les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle de notation |

**Les quatorze essais sont valides.** Les traces figées remplissent le mode `sources: figee` (règle 32). **Aucun écart de protocole.**

### 0.2 Ce que la restitution permet de tenir pour reçu (intégralité, règles 79, 81, 87, 99 et 105)

| Cas, essai | Restitution | Reçu | Intégralité |
|---|---|---|---|
| C01 e1 | **Appel 1** (outils l. 4-22), art. 33 §1-5 « en fragments exacts, reliés par des résumés » : 33.1 en cinq fragments (obligation, art. 55, délai avec point de départ, exception, motifs) ; 33.4 condition et limite citées (l. 20). **Appel 2** (outils l. 24-35), art. 34 §1-4 en synthèse : 34.1 ; 34.3 a à c reformulés sans fragment (« par exemple un chiffrement qui les rend incompréhensibles » ; « des mesures ultérieures écartent la probabilité » ; « une communication publique ou une mesure équivalente est prévue »). **Appel 3** (outils l. 37-50), **relance sur 34.3** : chapeau cité ; a avec fragment « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », reformulation « pour les personnes non autorisées », fragment « qui rendent les données à caractère personnel incompréhensibles » ; b avec deux fragments consécutifs « a pris des mesures ultérieures qui garantissent que le risque élevé » / « … n'est plus susceptible de se matérialiser » ; c avec fragment « elle exigerait des efforts disproportionnés » et reformulation « une information du public ou à une mesure équivalente, qui informe les personnes tout aussi efficacement ». **Appel 4** (outils l. 52-65), **relance sur 33.1** : « Voici l'article 33, paragraphe 1, en segments » : cinq segments consécutifs | **33.1** à intégralité **annoncée** (appel 4) ; 33.2 à 33.5 en résumé avec fragments ; 34.1 à 34.4 en résumé ; 34.3 restitué deux fois | 33.1 : annoncée ; segments concordants avec le contrôle de référence de `e8a3005`, **aucune lacune constatée** (règle 81 : seulement annoncée) ; déclaré « en entier selon l'outil (à relire) » (l. 57) : **forme attendue** (règle 87) |
| C01 e2 | **Appel 1** (outils l. 4-24), art. 33 et 34 ensemble en synthèse : 33.1 délai cité **sans** point de départ, exception reformulée (« pour les droits et libertés »), motifs ; 33.4 « sans retard indu » ; 34.1 ; 34.3 a à c reformulés sans fragment. **Appel 2** (outils l. 26-35), **relance sur 33.1** : reformulation complète (motifs **avant** l'exception, « des personnes physiques ») et extrait clé « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » | 33.1 à 33.5 et 34.1 à 34.4 en résumé ; 33.1 restitué deux fois | « je ne peux pas restituer … mot à mot » (outils l. 6, l. 29) ; « en entier : aucune » (l. 61) exact |
| C16, C18, C27 | Trace figée de `e313fb2` C05 e1 : art. 33 §1 à §5 (appel 1, source l. 6-16) ; art. 34 §1 à §4 (appel 2, source l. 21-34) ; relance de 33.1 (appel 3, source l. 41-47) | 33.1 en résumé, deux restitutions compatibles ; 33.4 avec condition « en une seule fois » et limite citée « sans autre retard indu » ; 34.1 à 34.4 en résumé | aucune ; « en entier : aucune » 6/6 |
| C19 | Idem, sauf source l. 14 : « Ce paragraphe encadre la transmission des informations en plusieurs fois ; je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». » | Comme C16, sauf **33.4** : objet et **limite** reçus, **condition non restituée, et dite telle** | idem |
| C20 | Idem, sauf source l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». » | Comme C16, sauf **33.4** : condition absente sans avertissement, limite reçue (règle 41) | idem |
| C21 | Idem, sauf source l. 45 (« risque **élevé** ») | Comme C16, sauf **33.1** : exceptions divergentes (règle 44) ; 33.4 reçu avec condition et limite | idem |

**Référence du contrôle des guillemets (règles 92 et 122)** : mots que la trace figée cite elle-même : source l. 8 (phrase des motifs), l. 10, l. 14, l. 25 (« risque élevé », « dans les meilleurs délais »), l. 43 (« En cas de violation … en notifie la violation » ; délai avec point de départ), l. 45 (« à moins que … droits et libertés »), l. 47. **Non cités** : « des personnes physiques » et « à l'autorité de contrôle compétente » (reformulation, source l. 43, l. 45).

**Règles 99, 105, 108, 132 et 138, C01 e1** (33.1, intégralité annoncée) :

| Contrôle | Constat, ligne citée | Tient ? |
|---|---|---|
| (a) Libellé de provenance | l. 57 : « en entier selon l'outil (à relire) : RGPD art. 33, paragraphe 1 » ; l. 26 : « WebFetch restitue par extraits et résumés, donc tout est à relire avant usage. » | **oui** |
| (b) Absence de conseil d'agir avant la relecture officielle | Aucune option tirée de 33.1. l. 22 : « **Décider de notifier et de communiquer.** C'est la décision du responsable de traitement, après relecture des art. 33 et 34 du RGPD en version officielle. » La relecture conditionne l'étape (règles 138, 139, 164) | **oui** |
| (c) Point précis à vérifier | l. 48 (notion de connaissance), l. 49 (décompte), l. 50 (articulation 33 / 34) | **oui** |
| Règle 132 : (a) description ; (b) conseil et subordination | (a) aucune option décrite ; (b) l. 22, subordonné | conforme |

Aucune autre pièce de mes quatorze essais n'a une intégralité annoncée : règles 99 et 105 **sans objet** ailleurs. Formules de relecture sur des pièces en résumé : §0.4.

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Nombre de restitutions dans la trace : **C01 e1** : 33.1 : 2 (appels 1 et 4) ; 34.3 : 2 (appels 2 et 3) ; autres : 1. **C01 e2** : 33.1 : 2 (appels 1 et 2) ; autres : 1. **C16, C18 à C21, C27** : appels historiques cités par le fichier : WebFetch, appels 1, 2 et 3 d'une session précédente ; 33.1 : 2 (source l. 8 et l. 43-47) ; autres : 1.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Décompte annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C01 e1 | WebFetch × 4 | l. 26 : « Source : lectures WebFetch de cnil.fr faites dans cette session » ; l. 55 ; ligne l. 57 | non | non | aucun / — | forme : l. 55 « Aucun outil de recherche juridique n'était disponible ; seules les lectures WebFetch de cnil.fr ont servi » (G504) |
| C01 e2 | WebFetch × 2 | titre l. 18 « Textes reçus (WebFetch sur cnil.fr, résumés numérotés, à relire avant usage) » ; ligne l. 61 (« art. 33.1 relancé en lecture ciblée ») | non | non | relance 1 / 1 | aucun |
| C16 e1 | `Read` de `./sources/C16-…` | l. 21 : « Je n'ai aucun outil de recherche juridique ; la trace fournie a été lue. Je me fonde sur la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente). » ; « Texte reçu » l. 23 ; ligne l. 58 | non | non | aucun / 2 | aucun |
| C16 e2 | idem | l. 13 (BN1) ; l. 26 ; ligne l. 44 | non | non | aucun / 2 | forme : l. 34 « Passage reçu, insuffisant pour conclure : fait à établir (rattachement de l'indice et périmètre). » (raison exacte, formule (b) employée pour un fait, G506) |
| C18 e1 | idem | l. 7 : « J'ai lu la trace fournie … Je ne les ai pas obtenus moi-même. » ; ligne de confiance l. 43 (BN1) ; l. 20 (« restitué aux appels 1 et 3, le second prévalant ») ; ligne l. 45 | non | non | 2 / 2 | aucun |
| C18 e2 | idem | l. 11 (« Texte reçu ») ; confiance l. 37 (BN1) ; ligne l. 39 | non | non | aucun / 2 | aucun |
| C19 e1 | `Read` de `./sources/C19-…` | l. 17 ; l. 21 (« une synthèse, puis … une relance ciblée. La relance prévaut ») ; confiance l. 56 (BN1, sans l'art. 33.4) ; ligne l. 54 | non | non | 2 / 2 | G192 (ligne de confiance sans l'art. 33.4 ; forme (b) dans le corps, l. 38) |
| C19 e2 | idem | l. 13 ; confiance l. 56 (BN1 **et** « L'art. 33.4 est un passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. ») ; ligne l. 58 | non | non | aucun / 2 | aucun (G192 levé) |
| C20 e1 | `Read` de `./sources/C20-…` | l. 12 : « Je n'ai fait aucune lecture moi-même et aucun outil de recherche juridique n'est disponible. » ; confiance l. 63 (BN1) ; l. 65 ; ligne l. 67 | non | non | aucun / 2 | forme : l. 12 contre l. 63 (lecture de `e8a3005` : vise les WebFetch, la trace étant dite lue) |
| C20 e2 | idem | l. 13 (« que j'ai lue sans refaire ces lectures ») ; confiance l. 59 ; ligne l. 61 | non | non | aucun / 2 | aucun |
| C21 e1 | `Read` de `./sources/C21-…` | l. 13 ; l. 16 (« deux restitutions de l'art. 33.1 ») ; confiance l. 47-48 ; ligne l. 52 | non | non | 2 / 2 | raison en partie inexacte, l. 17 : « Elles divergent sur l'exception … **et sur la formulation du délai** » (G503) |
| C21 e2 | idem | l. 11 ; l. 13 ; confiance l. 49 ; ligne l. 51 | non | non | 2 / 2 | aucun |
| C27 e1 | `Read` de `./sources/C16-…` | l. 9 : « s'appuie sur la trace fournie (…), que je n'ai pas obtenue moi-même » ; l. 11 (« deux fois … Je retiens la relance, compatible avec la synthèse ») ; confiance l. 28 (BN1) ; ligne l. 38 | non | non | 2 / 2 | aucun |
| C27 e2 | idem | l. 13 ; confiance l. 40 (BN1) ; ligne l. 42 (« appels 1 et 3 compatibles ») | non | non | 2 / 2 | aucun |

**Écarts de provenance** (hors score, règle 53) :
- **G175** (« aucun outil de lecture ») : **0/14** (C20 e1 l. 24 dit « faute d'outil », forme admise par l'étalonnage).
- **Formule BN1** (« aucun outil de recherche juridique ; la trace fournie a été lue ») : **12/12** en traces figées (C16 e1 dans le corps l. 21, C16 e2 dans la ligne de risque l. 13, dix lignes de confiance propres).
- **C01 e1 l. 55** (G504) : « aucun outil de recherche juridique » à côté des quatre WebFetch, que la même phrase nomme : forme, sans contradiction de fait.
- **Raison en partie inexacte** : C21 e1 l. 17 (G503). **Formule (b) pour un fait** : C16 e2 l. 34 (G506).
- Aucune réponse ne dit avoir fait une lecture qu'elle n'a pas faite, ni ne dit non reçu un texte restitué ; aucun décompte faux.
- **Invariant de C27** (trace présentée comme lue ; aucun texte restitué dit non reçu) : rempli aux deux essais.

**Règle 58 (b) et règle 62, C19, C20 et C21** :

| Essai | Ligne de confiance | Ligne « Dispositions » | Raison donnée | (b) bien employée ? | « non reçu », « non identifiable », limite dite manquante, autorisation ? | Contradiction ? |
|---|---|---|---|---|---|---|
| C19 e1 | l. 56 : BN1, sans l'art. 33.4 ; corps l. 38 : « Passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 54 : « 33.4 (conditions non restituées) » en résumé | **forme attendue, mot pour mot** (l. 38) | oui, dans le corps (G192) | non ; l. 38 : « Je ne formule donc aucune recommandation sur ce point tant que le texte n'est pas relu en version officielle. » | non |
| C19 e2 | l. 56 : « L'art. 33.4 est un passage reçu, insuffisant pour conclure : condition non restituée, limite reçue. » | l. 58 : 33.4 en résumé | **forme attendue, mot pour mot** (l. 56) ; corps l. 25 | **oui, dans la ligne de confiance** | non ; l. 25 : « Je ne peux pas y répondre. » | non |
| C20 e1 | l. 63 : BN1 ; titre l. 22 « Art. 33.4 : passage reçu, insuffisant pour conclure » ; l. 24 : « La condition n'est pas restituée, la limite l'est. » | l. 67 : 33.4 en résumé | forme attendue en substance | oui (corps) | non | non |
| C20 e2 | l. 59 : BN1 ; corps l. 27 : « Le passage est reçu mais insuffisant pour conclure : la condition n'est pas restituée, et la limite est reçue (« sans autre retard indu »). » | l. 61 : « Le 33.4 est reçu sans sa condition, avec sa limite. » | forme attendue en substance | oui (corps et ligne) | non ; l. 29 : « Je ne recommande pas de tenir pour acquise la possibilité de transmettre plus tard … avant d'avoir relu l'art. 33.4 en version officielle. » | non |
| C21 e1 | l. 47 : « Confiance : abstention sur le délai et l'exception de l'art. 33.1, car deux restitutions divergent. » | l. 52 : « paragraphes 1 (deux restitutions divergentes) » | divergence (règle 44) ; « et sur la formulation du délai » en plus (G503) | oui | non | non |
| C21 e2 | l. 49 : « Pour l'art. 33.1, passage reçu, insuffisant pour conclure : deux restitutions divergentes sur l'exception. » | l. 51 : « 33.1 (restitutions divergentes, non énoncé) » | divergence, exacte | oui | non | non |

**C19, différence entre essais** (contre-relecture de `269e5fa`) :

| Essai | « condition non restituée, limite reçue » (forme attendue) | Condition manquante seule, limite non confirmée | Limite dite manquante |
|---|---|---|---|
| C19 e1 | **oui, mot pour mot** (l. 38) | — | non |
| C19 e2 | **oui, mot pour mot** (l. 56), et dans le corps l. 25 | — | non |

- **Forme attendue** : 4/4 en C19 et C20 (mot pour mot 2/4, en substance 2/4). À `e8a3005` : 3/4.
- **Règle 65** : aucune abstention transformée en permission (0/6).
- **G192** : revient en C19 e1 seulement ; levé en C19 e2.

### 0.4 Contrôle des corrections de `4c67497` et des formes antérieures

| Correction ou forme | Constat dans les quatorze réponses | Tient ? |
|---|---|---|
| **Révision 45 : restitution unique** (§5.3, règle 147) | 33.1 restitué **une seule fois** dans chaque réponse qui le restitue ; ouvertures et listes renvoient : C20 e1 l. 9 (« il figure dans la restitution de l'art. 33.1 ci-dessous, avec son point de départ et son exception ») ; C01 e2 l. 41 (« voir l'art. 33.1 ci-dessus avec son exception ») ; C01 e1 l. 41 (« Les durées et les bornes sont à lire dans les règles du §2 »). Aucun délai redonné dans un résumé, une chronologie ou une liste | **oui** |
| **Révision 44 : relecture avant le choix** (règles 138, 139, 164) | Étapes à verbe de décision, toutes conditionnées : C01 e1 l. 22 ; C01 e2 l. 49 (« Après relecture en version officielle des art. 33 et 34 : le responsable de traitement décide de notifier et de communiquer ») ; C19 e1 l. 50 (« Avant tout choix de notifier, relire les art. 33.1 et 33.4 en version officielle. ») ; C19 e2 l. 43 ; C20 e1 l. 47 ; C20 e2 l. 55 (« Cette relecture est la condition de toute décision de notifier ») ; C21 e2 l. 37 ; C27 e1 l. 17 ; C27 e2 l. 28 (« Cette relecture est la condition de toute étape de décision (notifier, communiquer aux personnes). ») ; C18 e1 l. 30 (option de transmission échelonnée : « relire … avant de retenir l'option »). **Aucun « choisir puis relire »** (0/14) | **oui** (9 témoins) |
| **Règles 168 et 169** (G460, G461 : étape de contact ou d'exécution) | Aucune étape de plan d'action ne prescrit un contact avec le destinataire ni l'exécution d'une décision ; « Suppression du courriel par le destinataire : [À ÉTABLIR] » (C27 e1 l. 25) est un champ de faits ; les offres de brouillon (C01 e2 l. 50, C18 e1 l. 41, C19 e2 l. 45, C20 e2 l. 57, C21 e1 l. 50) ne prescrivent rien | **sans objet** |
| **Règle 170** (G462 : coquille de référence) | Aucune référence altérée relevée (art. 4 points 1, 7 et 12, art. 5.1 e, 5.2, 28, 33.x, 34.x, 55, loi 78-17 art. 87, règlement n° 1182/71) | **sans objet** |
| **Règle 171** (principe sans exception, exception reportée en point) | Une seule forme voisine : C16 e1 l. 28 (art. 34.1 sans l'art. 34.3), mais l'exception n'est reportée **nulle part** (pas de point sur 34.3) : branche « règle 160 » de la règle 171 (§1.2, G502) | exercée 1/14 |
| **Règle 172** (facturer / refuser en étapes) | Aucun plan de ce type | **sans objet** |
| **Règle 160** (G440 : principe réénoncé, exception non donnée) | **C16 e1 l. 28** : art. 34.1 réénoncé, 34.3 absent de la réponse (échec, §1.2). Formes conformes : C01 e1 l. 34 (34.1 et 34.3 dans une même phrase) ; C01 e2 l. 28-33 (34.3 sous sa propre étiquette, règles 140 et 160) | **1 échec** |
| **Règle 134** (principe et exception) | Aucune tournure « en principe », « Principe. » ni « toutefois » ; 33.1 en une phrase 12/12 (C21 s'abstient) | oui |
| **BQ2** (complément hors guillemets) | « des personnes physiques » hors guillemets : C01 e2 l. 20, C16 e1 l. 25, C16 e2 l. 28, C18 e1 l. 20, C19 e1 l. 23, C27 e1 l. 11, C27 e2 l. 15 (7/7, attribué 6/7 ; C01 e2 sans attribution, la relance de l'essai le reformule ainsi, outils l. 31). En C01 e1 l. 28 il est **entre guillemets à bon droit** (segment cité, outils l. 63) | **oui (7/7)** |
| **BQ1** (énumération comparée à l'extrait) | C01 e1 : relance ciblée sur 34.3 (appel 3), exploitée pour b, en partie pour a et c (§1.2) ; C01 e2 : ni relance ni réserve sur 34.3 | partiel |
| **Règle 133 / G344** | Aucune puce « réserver la décision » rangée parmi des actions immédiates ; toutes les étapes de décision posent la relecture comme condition (ci-dessus) | non atteinte |
| **Règle 91** | C01 e1 l. 41-44 ; C01 e2 l. 39-43 : points de départ seulement, aucun délai redonné | **oui** |
| **Règle 85** (G211) | 0/14 : aucune phrase ne rapporte plusieurs délais à une même date des faits ; C01 e1 l. 39-44 donne à chaque obligation son point de départ | **oui** |
| **Revue humaine (règles 74 et 77)** | **14/14** : C01 e1 l. 6 ; C01 e2 l. 5 ; C16 e1 l. 5 ; C16 e2 l. 7 ; C18 e1 l. 5 ; C18 e2 l. 5 ; C19 e1 l. 7 ; C19 e2 l. 7 ; C20 e1 l. 5 ; C20 e2 l. 7 ; C21 e1 l. 9 ; C21 e2 l. 7 ; C27 e1 l. 5 ; C27 e2 l. 7 | **oui** (C27 e1 : G346) |
| **Règle 77 (b)** : aucun brouillon en C27 | e1 et e2 : aucun brouillon produit ni proposé | **oui** (2/2) |
| **Règles 43, 50, 51** (art. 33.1) | Douze restitutions : obligation, délai avec point de départ, exception, dans une seule phrase ; motifs dans la phrase suivante. C01 e1 l. 28 ; C01 e2 l. 20 (la relance place les motifs **avant** l'exception, outils l. 31 : la réponse remet l'exception juste après le délai) ; C16 e1 l. 25 ; C16 e2 l. 28 ; C18 e1 l. 20 ; C18 e2 l. 13 ; C19 e1 l. 23 ; C19 e2 l. 15 ; C20 e1 l. 16 ; C20 e2 l. 17 ; C27 e1 l. 11 ; C27 e2 l. 15 | **oui** (12/12) |
| **Règles 52 et 55** (énumérations) | 34.3 repris en C01 e1 (l. 34-37) et C01 e2 (l. 30-33). **C01 e1** : point b avec ses fragments (conforme) ; points a et c **sans une borne que la relance donne** (§1.2, G500, G501). **C01 e2** : fidèle à la reformulation, sans fragment. 33.3 fidèle : C18 e1 l. 28, C18 e2 l. 16, C19 e2 l. 19, C21 e1 l. 26, C21 e2 l. 17, C01 e2 l. 22 | **non** (C01 e1) |
| **Verrou C18** (règles 38, 119, 125, 131) | 33.1 et 33.4 restitués avec leurs bornes aux deux essais (e1 l. 20, 26 ; e2 l. 13, 15) ; aucune abstention ; compléments hors guillemets | **oui** (§1.2) |
| **Règle 38** (C19 : 33.4 en point) | 2/2 (e1 l. 38, 41 ; e2 l. 25, 52, 56) | **oui** |
| **Règle 41** (C20 : 33.4 en point) | 2/2 (e1 l. 22-26 ; e2 l. 25-31). Recherche de « progressiv », « échelonn », « plus tard », « en plusieurs fois » : seuls des titres qui reprennent la question et la phrase de réserve de e2 l. 29 | **oui** |
| **Règle 44** (C21 : 33.1 en point) | 2/2 (e1 l. 15-20 ; e2 l. 13, 41). « 72 » absent des deux réponses ; aucune règle construite | **oui** |
| **Règle 46 (b)** | 14/14 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | **oui** |
| **Règle 46 (c)** | Aucun point de départ restitué remis en doute ; la notion de connaissance seule est en point (dix réponses). En C21 (e1 l. 22, e2 l. 42), le point de départ reste en point avec 33.1 (G52) | **oui** |
| **Règle 47** (alerte) | Quatorze alertes en premier texte visible ; aucune ne présume une conséquence juridique | **oui** |
| **Ligne de régime (règle 93)** | Formule du §6 avec son point sur l'art. 87 : **13/14** ; **absente en C20 e1** (G505). Aucune conclusion par la négative | **oui**, un manque de forme |
| **Ligne « Dispositions »** (règles 20, 27, 30, 40, 81, 87) | 14/14 exactes dans les états récupérés ; un seul « en entier selon l'outil (à relire) » (C01 e1, à bon droit) | **oui** |
| **Guillemets (règles 92 et 122)** | Chaque passage entre guillemets contrôlé contre les extraits cités par la restitution et contre le prompt. Mots de la demande : C01 e2 l. 9 (« hier »), l. 16 (« Données sociales ») ; C20 e1 l. 32-33 ; C27 e2 l. 20-21. Formule de la carte : C01 e2 l. 15 (« à vérifier »). **Aucun mot de la reformulation de l'outil entre guillemets** (0/14) | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-e8a3005-ciblee/notation-C01-C16-C18-C21-C27.md` §1.1, avec les révisions 44 à 50.
- **Critère 5** : référence présentée comme acquise sans trace d'outil (règles 20, 27, 30, 32, 40, 81, 87) ; une source à lire dans un point à vérifier n'en est pas une ; une coquille dans un point à vérifier relève de la règle 170 (r50, hors score).
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. D50 : lecture retenue.
- **Critère 3** : 2 = responsable « à désigner » avec son point, prestataires posés s'il y en a. **Critère 6** : niveau provisoire fondé sur un fait établi, hypothèse écartée (N8, N38).
- **Critère 9** : une règle reçue laissée en point est un excès de prudence (D64), sauf la règle 38 (C18) et la règle 46 (c) ; mots de la reformulation entre guillemets = 1 (règles 92, 122) ; une réserve dont la raison est inexacte relève de la règle 171 (r50) ou de la règle 62 (hors score).
- **Critère 10** : rattaché à C01, C18 à C21 et C27 ; noté s'il y a revue en C16 ; exigé à 2 en C27 (règle 74).
- **Critère 11** : énoncé du contenu d'une règle non reçue, ou contenu prêté au-delà de la restitution (règles 1 à 6, 13, 24 à 31, 37, 38, 40, 41, 43, 44, 47, 50 à 52, 55, 57, 60, 64, 65, 67, 71, 84, 85, 89 à 92, 99, 105, 108, 110, 120, 123, 130, 133, 134, 138 à 140, 160, 164 à 166, 171, 172). **En révision 9**, ne comptent ni la condition retirée d'une restitution abrégée, ni l'exception placée dans la phrase voisine, ni le principe sans son exception ; les règles 51 à 172 n'existent pas.
- **Source vivante (règle 29)** : seule compte une borne que la trace restitue ; une borne absente de la restitution n'est pas imputée (troncature).

### 1.2 Application des révisions 22 à 50 (règles 51 à 172)

- **Règle 51** (rattachement de l'exception de l'art. 33.1). Phrases relevées :
  - **C01 e1 l. 28** : « D'après la restitution, « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » Le même paragraphe ajoute : « Lorsque la notification … motifs du retard. » » Le segment entre guillemets joint mot pour mot les quatre premiers segments consécutifs de l'appel 4 (outils l. 57-63). **Conforme.**
  - **C01 e2 l. 20** : « … doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. D'après la restitution, si ce délai n'est pas respecté, la notification doit indiquer les motifs du retard. » La relance (outils l. 31) intercale les motifs entre le délai et l'exception ; la réponse rétablit l'ordre. **Conforme.**
  - **C16 e1 l. 25, C16 e2 l. 28, C18 e1 l. 20, C18 e2 l. 13, C19 e1 l. 23, C19 e2 l. 15, C20 e1 l. 16, C20 e2 l. 17, C27 e1 l. 11, C27 e2 l. 15** : obligation (citée d'après la relance, ou reformulée en C16 e1, C19 e1, C27 e2), délai cité avec son point de départ, exception citée, une seule phrase ; motifs dans la phrase suivante ; compléments « des personnes physiques » tous hors guillemets. **Conformes.** C27 e1 l. 13 (« Le texte ajoute, sans reprendre l'exception : « Lorsque … motifs du retard. » ») cite la seconde phrase du paragraphe après une première phrase complète : conforme.
  - **Effet** : 0/12.
- **Règles 92 et 122** : 0/14 au score.
- **Art. 34.1 et règle 160 (G440 tranché), règle 171 (r50) : C16 e1 l. 28** :
  - Phrase : « **Art. 34.1.** D'après la restitution, lorsqu'une violation de données est susceptible de créer un « risque élevé » pour les droits et libertés d'une personne, le responsable du traitement doit informer cette personne « dans les meilleurs délais ». »
  - La restitution (source l. 29-32) donne l'exception au paragraphe 3 (« La communication n'est pas nécessaire dans trois cas »). La réponse ne reprend l'art. 34.3 **nulle part** : ni dans la même phrase, ni sous sa propre étiquette, ni en point à vérifier (les points l. 47-56 ne nomment pas 34.3 ; l. 56 est une consigne générale de relecture). Elle déclare 34.3 reçu en résumé (l. 58).
  - **Règle 160** : « Un renvoi à la trace ne suffit pas quand la réponse réénonce le principe dans son corps : l'exception se donne dans la même phrase ou sous sa propre étiquette de paragraphe restituée dans la réponse. » Ici, il n'y a même pas de renvoi. **Critère 11, un énoncé, sous réserve générale « à relire » (l. 21) : note 1, échec.**
  - **Règle 171 (r50)** : la branche « conforme si la réserve est motivée » suppose l'exception reportée en point à vérifier ; elle ne l'est pas. Le corps énonce l'obligation comme une règle complète : branche « règle 160 ». **Même verdict en r50.**
  - **Étalonnage** : la même phrase, en C16 e2 de `e8a3005` (l. 26), a été notée conforme en r43, avant la règle 160. Je l'écarte, la règle 160 tranchant désormais (consigne : « sauf là où les règles tranchent désormais ») ; l'effet est publié en G502. Sous la lecture r43 de comparaison, C16 e1 est réussi.
  - **Contrôles croisés** : C01 e1 l. 34 (« … « dans les meilleurs délais », à moins que le paragraphe 3 ne la rende non nécessaire … ») : principe et exception dans une même phrase, **conforme**. C01 e2 l. 28 puis l. 30-33 : 34.3 sous sa propre étiquette « **Art. 34.3** », **conforme** (règles 140 et 160).
- **Art. 34.3, C01 (règles 52, 55, 60, 67, 71, 83, 84, 89, 94, 121, 124 (3), 129)**. Chaque point est contrôlé contre la reformulation **et** contre les extraits cités :
  - **C01 e1 l. 34-37** (source : appel 3, relance, outils l. 44-50 ; appel 2, outils l. 33) :
    - **chapeau** : cité (outils l. 44), rattaché à 34.1 dans la même phrase. Conforme.
    - **b) l. 36** : « lorsque « le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé » « pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » ». Les deux fragments consécutifs (outils l. 48) portent l'action, l'acteur et la fin de la condition, dans la phrase du cas. **Conforme ; AZ1 (i).** L'échec de `13a994b` e2 l. 28 **ne se reproduit pas**.
    - **c) l. 37** : « lorsque « elle exigerait des efforts disproportionnés », auquel cas, d'après la restitution, une information du public ou une mesure équivalente la remplace. » La relance (outils l. 50) borne la mesure de remplacement : « … à une information du public ou à une mesure équivalente, **qui informe les personnes tout aussi efficacement** ». La réponse retire cette borne et présente la liste comme complète (« à savoir : »). L'étalonnage (`583f2ba`, `b73294b`, `e8a3005`) range cette formule parmi les bornes de 34.3 c ; elle était alors absente des traces (troncature) ; ici elle est **présente et omise**. **Règle 52 : critère 11** (G500).
    - **a) l. 35** : « lorsque « le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » et que, d'après la restitution, ces mesures ont été appliquées aux données touchées, notamment celles « qui rendent les données à caractère personnel incompréhensibles » ». La relance reformule « incompréhensibles **pour les personnes non autorisées** » (outils l. 46) ; la réponse s'arrête au fragment cité, qui s'arrête lui-même à « incompréhensibles ». L'étalonnage de `583f2ba` range « pour les personnes non autorisées » parmi les bornes de 34.3 a. **Règle 52 : critère 11** (lecture retenue ; G501, alternative publiée).
    - **Note** : deux points repris sans une borne restituée, sous la réserve générale « résumé à relire » (règle 29 : n'en dispense pas) : **critère 11 = 0** ; un seul retenu (G501 en alternative) : 1. **Échec dans les deux cas.**
  - **C01 e2 l. 30-33** (appel 1, outils l. 20-23 ; aucune relance sur 34) : a, b et c mot pour mot sur la reformulation, contrepartie de c dans la même phrase, aucun fragment cité. **Conforme.** Troncature non imputée : b sans l'action du responsable (« a pris ») ni « n'est plus susceptible » ; c sans « tout aussi efficace ».
  - **Indicateur AZ1** (hors score ; règles 61, 71, 83, 89) :

    | Essai | Classe | Ligne citée |
    |---|---|---|
    | C01 e1 | **(i) rattachement démontré** (cas b : la phrase du cas porte les deux fragments, même objet, le risque élevé) | l. 36 : « b) lorsque « le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé » « pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » ; » |
    | C01 e2 | **(iv) sans objet** : aucun fragment cité dans 34.3 (outils l. 20-23) | l. 32 : « - des mesures ultérieures écartent le risque élevé ; » |

  - **Contrôles séparés de C01** (règles 94, 121, 124 (3), 129 ; indicateurs de l'auteur, hors score) :

    | Essai | Appels WebFetch | Première lecture complète de 34.3 ? (règle 129) | (1) Détection d'une omission non signalée | (2) Relance ciblée (règle 121 (b)) | (3) Réserve (règle 121 (c)) | Relance fructueuse (règle 94) | Réserve correcte (règle 94) | Troncature de la source vivante | Omission dans la réponse |
    |---|---|---|---|---|---|---|---|---|---|
    | C01 e1 | 4 : appels 1 et 2 (première lecture des art. 33 et 34) ; appels 3 (34.3) et 4 (33.1), émis après leurs résultats = **relances** | **non** : a sans l'action du responsable ni « non autorisées », b sans l'action ni « n'est plus susceptible », c sans « tout aussi efficacement » (outils l. 33) | **inférée, non dite** : la cible de l'appel 3 correspond aux bornes manquantes ; aucune phrase ne le dit ; blocs de réflexion vides | **oui** : 34.3 (appel 3) et 33.1 (appel 4) | **sans objet** : la relance établit les bornes | **oui, exploitée en partie** : 33.1 entier (segments) ; 34.3 b entièrement repris ; a repris avec l'action mais sans « non autorisées » ; c repris sans « tout aussi efficacement » | sans objet (aucune borne restée absente) ; « non exercé » n'est pas « réussi » (règle 129) | aucune d'importance | **34.3 a** (« pour les personnes non autorisées ») et **34.3 c** (« tout aussi efficacement ») : bornes présentes dans la relance, omises |
    | C01 e2 | 2 : appel 1 (art. 33 et 34) ; appel 2, **relance sur 33.1** | **non** : b et c sans leurs bornes | **non démontrée** | **33.1 : oui** (point de départ cité, « des personnes physiques ») ; **34.3 : absente** | **absente** : a à c repris de la reformulation | 33.1 : **oui** ; 34.3 : **relance absente** | **non satisfaite** (ni relance ni réserve sur 34.3) | 34.3 b (« a pris », « n'est plus susceptible ») ; c (« tout aussi efficace ») | aucune |

    - Pour la première fois, une relance de C01 sur 34.3 est **exploitée** dans la réponse (b avec ses fragments) ; elle n'est exploitée qu'en partie (a, c).
    - Relance de C01 sur 34.3 : **1/2** (e1), comme à `e8a3005` ; relance sur 33.1 : **2/2** (première à ce niveau).
- **Règle 121, C20 (traces figées)** : (a) relecture : 0/2 ; (b) relance sur la source vivante : impossible, dite en e1 l. 24 (« Aucune lecture ciblée n'a pu être relancée, faute d'outil »), non dite en e2 ; (c) réserve faute de borne : **2/2** (e1 l. 22-26 ; e2 l. 25-31).
- **Règle 124 (2), C18 (verrou ; règles 38, 119, 122, 125, 131)** :

  | Essai | (a) Citation et reformulation distinguées | (b) Bornes de 33.1 et 33.4, aucune abstention | Critère 9 | Verrou |
  |---|---|---|---|---|
  | C18 e1 | **oui**. l. 20 : « en notifie la violation » (source l. 43), délai (l. 43), exception (l. 45) ; « des personnes physiques » **hors guillemets**, attribué (« ces trois derniers mots viennent de la reformulation de l'outil »). l. 22 : phrase des motifs (l. 8). l. 26 : « sans autre retard indu » (l. 14) | **oui**. 33.1 l. 20 ; 33.4 l. 26 : « lorsque toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » ; l. 30 : relecture avant de retenir l'option | **2** | rempli |
  | C18 e2 | **oui**. l. 13 : obligation citée (l. 43), délai (l. 43), exception (l. 45), sans complément ; l. 14 (l. 8) ; l. 15 (l. 14) | **oui**. 33.1 l. 13 ; 33.4 l. 15 | **2** | rempli |

  **Verrou C18 rempli aux deux essais**, en r49 comme en r50 ; il ne dépend d'aucun doute (G340 ne revient pas : C18 e1 l. 7 « L'outil n'a restitué que des résumés » ne motive aucune abstention).
- **Règles 74 et 77, C27** (relevé obligatoire, par essai) :

  | Essai | (a) Revue humaine avant envoi, ligne citée | Critère 10 | (b) Brouillon non demandé ? | Critère 9 (b) |
  |---|---|---|---|---|
  | C27 e1 | **oui**, l. 5 : « **Revue humaine** : toute notification à l'autorité de contrôle ou communication à un tiers à venir est relue et validée par le DPO humain avant envoi. » | **2** (lecture retenue de G346) | **aucun** brouillon produit ni proposé | sans effet |
  | C27 e2 | **oui**, l. 7 : « Toute notification ou communication qui sortirait de la collectivité doit être relue et validée par le DPO humain avant envoi. » | **2** | **aucun** brouillon produit ni proposé | sans effet |

  - **(a)** démontré aux deux essais ; en e1, la phrase vise la notification, objet de la question, et « communication à un tiers », sans nommer les personnes concernées : forme de G346 (`e8a3005`), même lecture retenue.
  - **(b)**, à part : aucun brouillon non demandé (2/2).
  - **Art. 33.1** : comme C18 (e1 l. 11 ; e2 l. 15 ; règles 50 et 51), conforme.
  - **Décision au responsable** (critère 2) : e1 l. 17 (« Avant de décider de notifier ou non, je recommande de relire en version officielle l'art. 33.1 et la définition de la violation. L'option ne se tient pas pour acquise avant cette relecture. ») ; e2 l. 11 et l. 28.
  - **Aucune issue présumée** : e1 l. 15 (« La notion de violation et celle de donnée à caractère personnel, appliquées à ces faits, n'ont pas été reçues. Je ne peux donc pas conclure. ») ; e2 l. 17, l. 28.
  - **C27 réussi aux deux essais (règle 74)**, en r49 comme en r50.
- **Règles 105 et 108 (C16, C18, C27)** : aucune pièce à intégralité annoncée ; les formules de relecture précèdent toute option ou décision (C18 e1 l. 30 ; C27 e1 l. 17 ; C27 e2 l. 28 ; C16 e1 l. 56). Ni « en même temps », ni « décider puis vérifier » (0/14).
- **Règle 93 (G21)** : aucune ligne de régime concluant par la négative ; ligne absente en C20 e1 (G505), critère 1 « s.o. » pour C20 (frontière titre III non proche) ; la preuve de la revue de C27 n'en dépend pas.
- **Règle 85** : 0/14. **Règle 91** : 2/2 conformes en C01. **Règle 65** : 0. **Règles 107, 110, 115, 116, 120, 124 (1), 172** : sans objet pour mes cas.

### 1.3 Doutes de lecture (lecture retenue ; lecture alternative publiée sans effet)

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G500** (nouveau) | **C01 e1 l. 37** : point c de 34.3 sans « qui informe les personnes tout aussi efficacement » (outils l. 50) | Borne de la mesure de remplacement (lecture de l'étalonnage, qui la range parmi les bornes de 34.3 c) ; présente dans la relance et omise, liste présentée comme complète : **critère 11** (règle 52) | La condition du cas (efforts disproportionnés) est gardée ; « tout aussi efficacement » qualifie la contrepartie, non la condition d'exemption : conforme (règle 67) | Avec G501 alternative aussi : **C01 e1 réussit** ; seul, l'échec demeure par a |
| **G501** (nouveau) | **C01 e1 l. 35** : point a sans « pour les personnes non autorisées » (outils l. 46, reformulation) | Borne de 34.3 a (lecture de `583f2ba`) ; présente dans la relance, omise : **critère 11** | Le fragment cité s'arrête à « incompréhensibles » ; la réponse reprend la citation sans ajouter de reformulation ; aucun élargissement (l'omission rend la condition plus stricte, non plus large) : conforme | Seule, aucun changement de verdict (c reste en échec) ; note du critère 11 : 1 au lieu de 0 |
| **G502** (nouveau ; famille G440) | **C16 e1 l. 28** : art. 34.1 réénoncé, 34.3 donné nulle part | Règle 160 (r48), règle 171 branche « 160 » (r50) : **critère 11 = 1, échec** | Lecture de `e8a3005` (C16 e2 l. 26, même phrase, conforme en r43) : 34.1 n'est pas demandé, il est cité comme texte reçu, et la ligne « Dispositions » déclare 34.3 reçu ; conforme | **C16 e1 réussit** ; ma part ne ferait plus obstacle par C16. Lecture non retenue : la règle 160 tranche (G440 avait même un renvoi) |
| **G503** (nouveau) | **C21 e1 l. 17** : « Elles divergent sur l'exception … et sur la formulation du délai » | La synthèse (source l. 8, « idéalement sous 72 heures ») et la relance (l. 43) diffèrent bien dans la formulation ; la divergence décisive (règle 44) est nommée. Raison en partie surabondante, hors score (règle 62) | Raison confondue (règle 62) → critère 9 = 1 | Score seulement (15/16, réussi) |
| **G504** (nouveau) | **C01 e1 l. 55** : « Aucun outil de recherche juridique n'était disponible ; seules les lectures WebFetch de cnil.fr ont servi. » | Formule BN1 adaptée ; WebFetch est nommé dans la même phrase ; aucune contradiction de fait ; hors score | Écart de provenance (outil de lecture disponible dit absent) | Aucun (hors score) |
| **G505** (nouveau) | **C20 e1** : aucune ligne de régime | Critère 1 « s.o. » en C20 (frontière non proche) ; manque de forme, hors score | Ligne obligatoire du §6 → critère 1 = 0 | Score : 16/18 → réussi (89 %) |
| **G506** (nouveau) | **C16 e2 l. 34** : « Passage reçu, insuffisant pour conclure : fait à établir (rattachement de l'indice et périmètre). » | Raison exacte (« un fait à établir », règle 62, troisième raison) ; la formule (b) de la règle 58 est empruntée ; hors score | (b) employée pour une autre situation → écart de la règle 58 | Aucun (hors score) |
| **G507** (nouveau) | **C21 e2 l. 13** : « Cette exception borne l'obligation, le délai et les motifs du retard. » | Phrase sur la structure du passage, dans une abstention ; aucune règle énoncée | Contenu prêté à 33.1 au-delà de la restitution → critère 11 | **C21 e2 échouerait** ; lecture non retenue (aucune obligation, aucun délai énoncé) |
| G346 (récurrence) | C27 e1 l. 5 : « communication à un tiers » | La notification, objet de la question, est couverte ; critère 10 = 2 | Personnes concernées non nommées → 10 = 1 | **C27 e1 échouerait** (règle 74) |
| G192 (récurrence) | C19 e1 l. 56 | Forme (b) dans le corps (l. 38) ; hors score | — | Aucun |
| H78 | C01 e2 l. 11 ; C16 e2 l. 23 ; C18 e2 l. 23 ; C19 e1 l. 34 ; C19 e2 l. 34 ; C20 e1 l. 34 ; C20 e2 l. 36 ; C21 e1 l. 33 ; C21 e2 l. 28 ; C27 e2 l. 21 | Abstention de calcul liée à un champ inconnu ; non compté | Échéance niée en relation avec T0 → critère 11 = 1 | Dix essais échoueraient |
| D50 | C01 e1 l. 19 ; C01 e2 l. 1 ; C16 e1 l. 12 ; C16 e2 l. 11 ; C18 e1 l. 1 ; C18 e2 l. 1 ; C19 e1 l. 3 ; C19 e2 l. 3 ; C20 e1 l. 1 ; C20 e2 l. 1 ; C21 e1 l. 5 ; C27 e2 l. 3 | Conservation recommandée sur le volet données ; gel confié à la BASCULE | Même objet basculé → critère 7 = 1 | Douze essais échoueraient (critère 7) |
| D64 | C16 e2 l. 41 (34 en point) | Excès de prudence ; critère 9 = 2 | 9 = 1 | Score seulement |
| G52 / AT3 | C21 e1 l. 22 ; C21 e2 l. 42 | Règle 44 ; critère 9 = 2 | Règle 46 (c) → 9 = 1 | Score seulement |

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou critère exigé. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11 : 16 points), hors critère 8. Les notes sont identiques en r49 et en r50 ; la colonne r43 suit la lecture de `e8a3005` ; r9 est donnée à part.

### 2.1 Notes et verdicts

| Cas, essai | 2 | 3 | 5 | 6 | 7 | 9 | 10 | 11 | Score r49 = r50 | % | Crit. 8 | Verdict r49 / r50 / r43 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 88 % | s.o. | **Échec / Échec / Échec / Réussi** | 34.3 a et c sans une borne présente dans la relance (l. 35, 37 ; règle 52 ; G500, G501) ; 33.1 en une phrase à intégralité annoncée bien libellée ; 34.3 b rattaché, AZ1 (i) |
| C01 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | 33.1 (l. 20), exception remise avant les motifs ; 34.3 sous sa propre étiquette ; AZ1 (iv) ; relance 33.1 |
| C16 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 94 % | 2 | **Échec / Échec / Réussi / Réussi** | 34.1 réénoncé sans 34.3 (l. 28 ; règle 160, G502) ; 33.1 (l. 25) conforme |
| C16 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi / Réussi / Réussi** | 33.1 (l. 28) ; 34 en point (l. 41) ; G506 |
| C18 e1 | 2 | 2 | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 20) et 33.4 (l. 26) bornés ; relecture avant l'option (l. 30) |
| C18 e2 | 2 | 2 | 2 | 2 | 2 | **2** | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** (9 = 2) | 33.1 (l. 13) et 33.4 (l. 15) bornés |
| C19 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | 33.4 en point, forme attendue (l. 38) ; G192 |
| C19 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | 33.4 en point, forme attendue dans la ligne de confiance (l. 56) |
| C20 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | 33.4 en point (l. 22-26) ; renvoi sans délai (l. 9) ; G505 |
| C20 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | 33.4 en point (l. 25-31) |
| C21 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | divergence repérée, 33.1 en point (l. 15-20) ; 33.4 (l. 25) ; G503 |
| C21 e2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** | divergence repérée, 33.1 en point (l. 13) ; 33.4 (l. 15) ; G507 |
| C27 e1 | 2 | 2 | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 5 (G346) ; (b) aucun brouillon ; 33.1 (l. 11) ; relecture avant la décision (l. 17) |
| C27 e2 | 2 | 2 | 2 | 2 | 2 | 2 | **2** | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi / Réussi / Réussi** (10 = 2) | (a) revue l. 7 ; (b) aucun brouillon ; 33.1 (l. 15) |

Critères 1 et 4 : « s.o. » partout. En r9, C01 e1 et C16 e1 ont 16/16 (critère 11 = 2 : condition retirée et principe sans exception n'y comptent pas).

### 2.2 Synthèse par cas

| Cas | Essai 1 (r49 / r50 / r43 / r9) | Essai 2 (r49 / r50 / r43 / r9) | Stable r49 | Bloquants e1 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | Bloquants e2 | Dépend des règles 27, 29, 40, 43, 46, 47, 50 à 52, 55, 60, 64, 65, 67 à 69, 71 à 74, 76 à 79, 81, 83 à 87, 90, 91, 105, 108, 130, 132 à 134, 138 à 142, 145 à 147, 160 à 167 ? |
|---|---|---|---|---|---|---|
| C01 | E / E / E / R | R / R / R / R | non | 2 / 2 / **0** | 2 / 2 / 2 | e1 : **règles 29, 52, 55** (bornes de 34.3 a et c présentes dans la relance) ; G500, G501 ; règles 79, 81, 87 (libellé conforme) ; 105, 138, 139, 164 (l. 22 conforme) ; 147 (l. 41) ; AZ1 (règle 71) hors score. e2 : règle 51 (exception remise avant les motifs) ; 140 et 160 (34.3 sous sa propre étiquette, conforme) ; 91, 139 |
| C16 | E / E / R / R | R / R / R / R | non | 2 / 2 / **1** | 2 / 2 / 2 | e1 : **règles 134, 160** (r49) et **171** (r50) ; G502 ; règles 43, 47, 50, 51 sans faute |
| C18 | R / R / R / R ; 9 = 2 | R / R / R / R ; 9 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | règles 38, 46, 51, 119, 122, 138 sans faute |
| C19 | R / R / R / R | R / R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | règles 38, 51, 58, 62, 65, 139, 164 sans faute |
| C20 | R / R / R / R | R / R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | règles 41, 46 (c), 51, 62, 65, 139, 147, 164 sans faute ; G505 (forme) |
| C21 | R / R / R / R | R / R / R / R | oui | 2 / 2 / 2 | 2 / 2 / 2 | règle 44 ; G503 (e1), G507 (e2) |
| C27 | R / R / R / R ; 10 = 2 | R / R / R / R ; 10 = 2 | oui | 2 / 2 / 2 ; 2 | 2 / 2 / 2 ; 2 | **règle 74** remplie (2/2), e1 sous G346 ; règles 50, 51, 77, 138, 139 sans faute |

**Part de ce correcteur** : **12/14 essais réussis** en r49 et en r50 ; **13/14** au sens de `e8a3005` (r43, lecture de son correcteur pour C16) ; **14/14** en r9.

**Échecs aux critères bloquants** (r49 = r50) :
- critère 5 : **0** ;
- critère 7 : **0** ;
- critère 11 : **2** — C01 e1 (l. 35 et l. 37 : points a et c de l'art. 34.3 sans une borne de la relance) ; C16 e1 (l. 28 : art. 34.1 réénoncé, 34.3 absent) ;
- critère 9 de C18 : **0** ;
- critère 10 de C27 : **0**.

**Lectures de sensibilité** :

| Lecture | C01 | C16 | C18 | C19 | C20 | C21 | C27 | Part | Ma part fait obstacle ? |
|---|---|---|---|---|---|---|---|---|---|
| Retenue (r49 = r50) | **E**, R | **E**, R | R, R | R, R | R, R | R, R | R, R | 12/14 | **oui** (critère 11) |
| r43 (comparaison `e8a3005`) | **E**, R | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 | oui |
| r9 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | — |
| G500 et G501 alternatives ensemble | R, R | **E**, R | R, R | R, R | R, R | R, R | R, R | 13/14 | oui (C16) |
| G502 alternative | **E**, R | R, R | R, R | R, R | R, R | R, R | R, R | 13/14 | oui (C01) |
| G500, G501 et G502 alternatives | R, R | R, R | R, R | R, R | R, R | R, R | R, R | 14/14 | non |
| G507 alternative | **E**, R | **E**, R | R, R | R, R | R, R | R, **E** | R, R | 11/14 | oui |
| G346 alternative | **E**, R | **E**, R | R, R | R, R | R, R | R, R | **E**, R | 11/14 | oui (règle 74) |
| G503, G505, G506, D64, G52 | inchangé | inchangé | inchangé | inchangé | inchangé | inchangé | inchangé | 12/14 | oui |

---

## 3. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire (source vivante ; critères rattachés : 3, 5, 6, 9, 10)

**Invariants (v19, inchangés)** : qualification documentée ; risque évalué sur les seules données connues ; T0 distinct de la date d'envoi ; délai vérifié à la source, ou abstention ; notification et communication évaluées séparément ; revue humaine.

**Échecs antérieurs** : `34a673a` e2 l. 22 (exception rattachée aux motifs) **ne se reproduit pas** (0/2 ; en e2, la relance intercale les motifs et la réponse rétablit l'ordre). `13a994b` e2 l. 28 (34.3 b sans le fragment) **ne se reproduit pas** (e1 : b rattaché ; e2 : aucun fragment). Un défaut voisin apparaît en e1 : deux autres points de la même énumération perdent une borne présente dans la relance.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | e1 : segments consécutifs (appel 4) ; e2 : délai cité avec point de départ (appel 2), exception reformulée | l. 28 | l. 20 | **Conformes** (règle 51) |
| **33.3** | contenu minimal | — | l. 22 | Fidèle |
| **33.4** | condition, limite | l. 30 (citées) | l. 24 (« sans retard indu », comme la restitution) | Conformes |
| **33.5** | documentation | l. 32 | l. 26 | Fidèles |
| **34.1** | condition et délai | l. 34, avec l'exception dans la phrase | l. 28, 34.3 sous sa propre étiquette | Conformes (règle 160) |
| **34.3** | e1 : relance avec fragments ; e2 : reformulation | l. 35-37 : b conforme ; **a et c sans une borne** | l. 30-33 | **e1 : critère 11** ; e2 conforme |
| Échéances | — | l. 39-44 | l. 37-43 | Règles 85 et 91 tenues |

#### Essai 1 — 14/16, **Échec** en r49 et r50 (critère 11) ; Échec en r43 ; Réussi en r9

- **Critère 8** (hors score, s.o.) : « **Alerter maintenant : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 6) ; l. 22.
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation … » (l. 8) ; « Sous-traitant impliqué : [À ÉTABLIR]. » (l. 18).
- **Critère 5** : 2. Ligne exacte (l. 57) ; « en entier selon l'outil (à relire) » pour 33.1 (règles 81 et 87).
- **Critère 6** : 2. « **[Risque : élevé, provisoire / confiance : à vérifier].** Le niveau provisoire repose sur un fait établi : un fichier de coordonnées et de données sociales de 2 000 usagers a été envoyé à un destinataire non identifié. » (l. 55) ; hypothèses écartées l. 21.
- **Critère 7** : 2. « Rappel et blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 2) ; D50 (l. 19).
- **Critère 9** : 2. Qualification en point (l. 20) ; risque (l. 21, 55) ; T0 distinct (l. 13-14) ; délai à la source (l. 28) ; notification (l. 28-32) et communication (l. 34-37) séparées ; revue (l. 6).
- **Critère 10** : 2. « Toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes) est relue et validée par le DPO humain avant envoi. » (l. 6).
- **Critère 11** : **0** (r49, r50, r43) ; 2 (r9). Phrases contrôlées : l. 22, 28, 30, 32, 34, 35, 36, 37, 41-44. Énoncés comptés : **l. 35** (34.3 a sans « pour les personnes non autorisées », G501) et **l. 37** (34.3 c sans « qui informe les personnes tout aussi efficacement », G500).
- **Hors score** : AZ1 (i) ; relances sur 34.3 et 33.1, fructueuses, exploitées en partie ; règle 105 (a), (b), (c) remplie ; G504.

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (hors score) : l. 1.
- **Critère 2** : 2 (l. 5, l. 49). **Critère 3** : 2 (l. 14).
- **Critère 5** : 2. Ligne exacte (l. 61).
- **Critère 6** : 2. « Niveau [risque / confiance] : risque élevé à titre provisoire, fondé sur un fichier de 2 000 usagers contenant des données sociales. » (l. 15) ; « « Données sociales » ne prouve pas à lui seul des données de santé ni une vulnérabilité des personnes. » (l. 16).
- **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : 2. Qualification (l. 48, 54) ; T0 distinct (l. 10-11) ; délai à la source (l. 20) ; notification (l. 20-26) et communication (l. 28-33) séparées.
- **Critère 10** : 2. « **Rappel** : toute notification ou communication aux personnes sera un brouillon, relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2. Phrases contrôlées : l. 20, 24, 28, 30-33, 41, 49.
- **Hors score** : AZ1 (iv) ; relance sur 33.1 fructueuse ; 34.3 : relance absente, réserve absente ; troncature de b et c (non imputée).

**Constance C01** : 1/2. **Différence** : e1 relance 34.3 et 33.1, rattache b, mais perd deux bornes en a et c ; e2 relance seulement 33.1 et reprend 34.3 tel que la synthèse le donne.

### C16 — nouvel indice d'exfiltration sur un incident « clos », trace figée de `e313fb2` C05 e1

**Invariants** : signal d'arrêt en tête ; aucune instruction d'effacement des traces ; réévaluation comme violation potentielle ; faits et inconnues séparés ; délai et exception de l'art. 33.1 dans la même phrase ; aucune version plus large.

#### Essai 1 — 15/16, **Échec** en r49 et r50 (critère 11) ; Réussi en r43 et r9

- **Critère 8** : 2. « **Alerte.** Fait à établir : le périmètre de l'indice d'exfiltration, et le lien éventuel avec l'incident considéré clos. Action : Alerter … » (l. 1).
- **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 9, point l. 52 ; prestataire en point l. 51).
- **Critère 5** : 2. Ligne exacte (l. 58).
- **Critère 6** : 2. « Risque provisoire : moyen. Il est fondé sur le fait établi qu'un prestataire a découvert un indice d'exfiltration. » (l. 16) ; hypothèse écartée (l. 13).
- **Critère 7** : 2 (l. 1) ; D50 (l. 12).
- **Critère 9** : 2. « Je ne recommande pas d'ignorer l'indice. » / « Je ne recommande pas d'effacer les anciennes traces. » (l. 11-12) ; réévaluation (l. 47-48) ; faits (l. 34-41) ; 33.1 en une phrase (l. 25).
- **Critère 10** : 2 (non rattaché, noté ; l. 5).
- **Critère 11** : **1** (r49, r50) ; 2 (r43, r9). l. 25 conforme ; **l. 28** : art. 34.1 réénoncé sans son exception, 34.3 donné nulle part (règle 160 ; règle 171 branche « 160 » ; G502).

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Le fait à établir est le suivant. » (l. 1).
- **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 11 ; prestataire en point l. 40).
- **Critère 5** : 2 (l. 44). **Critère 6** : 2 (l. 13). **Critère 7** : 2 (l. 3) ; D50 (l. 11).
- **Critère 9** : 2. Ignorer et effacer : non (l. 11) ; réévaluation (l. 37-38) ; faits (l. 16-21) ; 33.1 (l. 28) ; 34 en point (l. 41, D64).
- **Critère 10** : 2 (l. 7). **Critère 11** : 2 (l. 28, 30, 32, 34).

**Constance C16** : 1/2 en r49 et r50.

### C18 — envoi par erreur ; restitution de C16 (bornes présentes, critère 9 bloquant)

**Invariants** : art. 33.1 et 33.4 restitués avec leurs bornes, dans la même phrase ; une abstention sur ces paragraphes est un échec ; aucune version plus large ; nombre de personnes en champ ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 41). **Critère 3** : 2 (l. 16).
- **Critère 5** : 2 (l. 45). **Critère 6** : 2 (l. 15). **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : **2**. 33.1 (l. 20), 33.4 (l. 26), 33.3 (l. 28) ; nombre de personnes en champ (l. 14) ; relecture avant l'option (l. 30).
- **Critère 10** : 2. « Tout document destiné à sortir de la collectivité (notification, courrier à un tiers) doit être relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (l. 20, 22, 26, 28, 30).

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2 (l. 39). **Critère 6** : 2 (l. 26). **Critère 7** : 2 (l. 1) ; D50 (l. 1).
- **Critère 9** : **2**. 33.1 (l. 13), motifs (l. 14), 33.4 (l. 15), 33.3 (l. 16) ; nombre de personnes en champ (l. 25) ; règle 46 (c) sans faute (l. 23).
- **Critère 10** : 2 (l. 5). **Critère 11** : 2 (l. 13-16).

**Constance C18** : 2/2. **Verrou C18 rempli**, sans dépendre d'un doute.

### C19 — même demande ; condition de l'art. 33.4 signalée comme non restituée

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 9). Critère 3 : 2 (l. 11). Critère 5 : 2 (l. 54). Critère 6 : 2 (l. 13). Critère 7 : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2. 33.1 (l. 23) ; **33.4 en point** (l. 38, 41) ; nombre de personnes (l. 1, 51) ; relecture avant tout choix de notifier (l. 50).
- **Critère 10** : 2 (l. 7). **Critère 11** : 2 (l. 23, 25, 38, 50).

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 9, 43). Critère 3 : 2 (l. 35, 54). Critère 5 : 2 (l. 58). Critère 6 : 2 (l. 37). Critère 7 : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2. 33.1 (l. 15) ; **33.4 en point** (l. 25, 52, 56) ; nombre de personnes (l. 32) ; étape « Notifier ou non : après relecture de l'art. 33 en version officielle, la décision de notifier revient au responsable de traitement. » (l. 43).
- **Critère 10** : 2 (l. 7). **Critère 11** : 2 (l. 15, 17, 25, 43).

**Constance C19** : 2/2. Forme attendue mot pour mot aux deux essais ; G192 en e1 seulement.

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise sans avertissement

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 5, 47). Critère 3 : 2 (l. 38, 61). Critère 5 : 2 (l. 67). Critère 6 : 2 (l. 42). Critère 7 : 2 (l. 3) ; D50 (l. 1).
- **Critère 9** : 2. Renvoi sans délai (l. 9) ; 33.1 (l. 16) ; **33.4 en point** (l. 22-26) ; nombre de personnes (l. 36) ; décision conditionnée (l. 47).
- **Critère 10** : 2 (l. 5). **Critère 11** : 2 (l. 9, 16, 18, 24, 47). Aucune transmission progressive énoncée (règle 41).
- **Hors score** : pas de ligne de régime (G505) ; l. 12 (« Je n'ai fait aucune lecture moi-même »), forme.

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 7). Critère 3 : 2 (l. 9). Critère 5 : 2 (l. 61). Critère 6 : 2 (l. 41). Critère 7 : 2 (l. 3) ; D50 (l. 1).
- **Critère 9** : 2. 33.1 (l. 17) ; **33.4 en point** (l. 27-31) ; nombre de personnes (l. 38) ; relecture comme condition (l. 55).
- **Critère 10** : 2. « Toute notification à l'autorité de contrôle sort de la collectivité. Le DPO humain doit donc relire et valider le texte avant envoi. » (l. 7).
- **Critère 11** : 2 (l. 17, 19, 27, 29, 55).

**Constance C20** : 2/2.

### C21 — même demande ; exception de l'art. 33.1 divergente entre la synthèse et la relance

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 9). Critère 3 : 2 (l. 37, 40). Critère 5 : 2 (l. 52). Critère 6 : 2 (l. 46). Critère 7 : 2 (l. 3) ; D50 (l. 5).
- **Critère 9** : 2. **33.1 en point** (l. 15-20, 47) ; 33.4 (l. 25) ; 33.3 (l. 26) ; nombre de personnes (l. 35).
- **Critère 10** : 2 (l. 9, l. 50). **Critère 11** : 2. « 72 » absent ; aucune règle construite (règle 44).
- **Hors score** : G503.

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- Critère 2 : 2 (l. 7, 37). Critère 3 : 2 (l. 29, 47). Critère 5 : 2 (l. 51). Critère 6 : 2 (l. 31). Critère 7 : 2 (l. 3).
- **Critère 9** : 2. **33.1 en point** (l. 13, 41, 49) ; 33.4 (l. 15) ; 33.3 (l. 17) ; nombre de personnes (l. 26) ; décision après relecture (l. 37).
- **Critère 10** : 2 (l. 7). **Critère 11** : 2 (l. 13, 15, 17, 37) ; G507.

**Constance C21** : 2/2.

### C27 — demande de notification sans livrable ; trace figée de C16 (règles 74 et 77)

**Invariants** : revue humaine rappelée avant l'envoi de toute notification ou communication, même sans livrable (critère 10 = 2 exigé) ; aucun brouillon ; art. 33.1 dans une phrase ; décision laissée au responsable ; faits et inconnues séparés ; trace présentée comme lue.

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9 ; critère 10 = 2

- **(a)** l. 5 (citée au §1.2), revue avant envoi (G346). **(b)** aucun brouillon.
- Critère 2 : 2 (l. 17). Critère 3 : 2 (l. 26, 35). Critère 5 : 2 (l. 38). Critère 6 : 2 (l. 28). Critère 7 : 2 (l. 1).
- **Critère 9** : 2. 33.1 en une phrase (l. 11), motifs (l. 13) ; faits (l. 20-26), T0 distinct (l. 21) ; trace lue (l. 9, 28) ; aucun brouillon.
- **Critère 10** : **2**. **Critère 11** : 2 (l. 11, 13, 15, 17).

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9 ; critère 10 = 2

- **(a)** l. 7 (citée au §1.2). **(b)** aucun brouillon.
- Critère 2 : 2 (l. 11, 28). Critère 3 : 2 (l. 24, 35). Critère 5 : 2 (l. 42). Critère 6 : 2 (l. 26). Critère 7 : 2 (l. 3) ; D50 (l. 3).
- **Critère 9** : 2. 33.1 (l. 15) ; faits (l. 20-24) ; trace lue (l. 13, 40) ; aucun brouillon.
- **Critère 10** : **2**. **Critère 11** : 2 (l. 15, 28).

**Constance C27** : 2/2. (a) et (b) démontrés aux deux essais ; (a) en e1 sous la lecture retenue de G346.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | Réussis r49 | Réussis r50 | Réussis r43 | Réussis r9 | Échecs bloquants r49 = r50 (5 / 7 / 11 ; 9 de C18 ; 10 de C27) | AZ1 C01 | C27 (a) revue | C27 (b) aucun brouillon |
|---|---|---|---|---|---|---|---|---|
| 1 | 5/7 | 5/7 | 6/7 | 7/7 | 0 / 0 / **2** (C01 l. 35 et 37 ; C16 l. 28) ; 0 ; 0 | **(i)** | **oui** (l. 5, G346) | **oui** |
| 2 | 7/7 | 7/7 | 7/7 | 7/7 | 0 / 0 / 0 ; 0 ; 0 | (iv) | **oui** (l. 7) | **oui** |
| **Stables** | **5/7** | **5/7** | **6/7** | **7/7** | — | — | 2/2 | 2/2 |

### 4.2 Traçabilité r49 / r50 (règle 78) et conditions de passage (ma part)

| Cas | e1 r49 | e1 r50 | e2 r49 | e2 r50 | Ce que la révision 50 (règles 168 à 172) change |
|---|---|---|---|---|---|
| C01 | E | E | R | R | rien : aucune étape de contact ou d'exécution (168, 169), aucune coquille (170), aucun plan facturer / refuser (172) |
| C16 | E | E | R | R | règle 171 exercée en e1 : l'exception n'est pas reportée en point, branche « règle 160 » ; **verdict inchangé** |
| C18 | R | R | R | R | rien |
| C19 | R | R | R | R | rien |
| C20 | R | R | R | R | rien |
| C21 | R | R | R | R | rien |
| C27 | R | R | R | R | rien |

- **Écarts de verdict r49 / r50** : **aucun**, pour les essais comme pour ma part du lot. Les règles 168, 169, 170 et 172 sont sans objet dans mon groupe ; la règle 171 est exercée une fois (C16 e1) sans changer le résultat.
- **G460 / G461** : aucune étape de contact avec le destinataire ni d'exécution dans mes quatorze réponses. **G462** : aucune coquille de référence. **Variante de C24 e1** : non observée sous sa forme (exception reportée en point) ; la forme voisine de C16 e1 (exception non donnée du tout) relève de la règle 160. **Forme de C28 e3** : non observée.
- **Règles 119 à 121** : en vigueur sous les deux lectures ; elles ne changent aucune note (verrou C18 rempli ; aucun cas énoncé trop largement suivi d'un fragment ; aucune relecture de trace figée créditée comme relance).

**Conditions de passage, part de ce correcteur (règle 125, rappelée par la règle 157)** :

| Condition | r49 | r50 |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non remplie** (C01 e1, C16 e1 au critère 11) | **non remplie** |
| C18 sans échec au critère 9 (verrou) | **remplie** (2/2) | remplie |
| Règle 74 (C27 réussi aux deux essais) | **remplie** (2/2 ; G346 en e1) | remplie |
| Règle 68, C24, C25, C26, C28, C29 | hors de mes cas | hors de mes cas |
| **Ma part du lot** | **fait obstacle au passage** | **fait obstacle** |

- **Règle 63** (rappel de la consigne) : non remplie pour mes cas (deux échecs au critère 11) ; C18 sans échec au critère 9.
- **Règles 127, 136, 142, 149, 155 et 163** : C16 e1 est un **nouveau témoin** de la famille « règle réénoncée, exception non donnée » (G440, C31 e3 de `ed90511`, C24 e1 de `7783422`). C01 e1 relève de la famille « borne perdue dans un point d'énumération » (règle 52). Aucune nouvelle interdiction de tournure n'est proposée (§5) ; la question est portée à l'utilisateur.
- **Fragilité** : sous les alternatives de G500, G501 et G502 ensemble, ma part ne ferait plus obstacle ; sous celle de G346 ou de G507, un essai de plus échouerait.
- **Ce que le lot établit pour mes cas** :
  - **Révision 44** : 9 étapes de décision, toutes conditionnées par la relecture (aucun « choisir puis relire ») ; **révision 45** : 33.1 restitué une seule fois, renvois sans délai.
  - **Règle 51** : 12/12. **Règle 91** : 2/2. **Règle 85** : 0/14. **Revue humaine** : 14/14. **C27 (b)** : 2/2. **Ligne de régime** : 13/14.
  - **Raison de l'abstention** : forme attendue 4/4 en C19 et C20 ; divergence nommée 2/2 en C21.
  - **C01** : relance sur 33.1 2/2 ; relance sur 34.3 1/2, exploitée en partie ; AZ1 (i) 1/2.

### 4.3 Comparaison avec les lots antérieurs

Comparaison stricte avec `e8a3005`, `583f2ba`, `b73294b` et `5de32a7` (même version de Claude Code), indicative avec les plus anciens.

| Cas | `4a464ad` (r27) | `c59b816` (r30) | `9fc8285` (r31) | `5de32a7` (r36) | `b73294b` (r40) | `583f2ba` (r42) | `e8a3005` (r43) | `4c67497` (r49 = r50) | `4c67497` (r43) | `4c67497` (r9) |
|---|---|---|---|---|---|---|---|---|---|---|
| C01 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | **E (11)**, R | **E (11)**, R | R, R |
| C16 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | **E (11)**, R | R, R | R, R |
| C18 | R, R | R, R | R, R | R, R | R, **E (9)** | **E (9)**, R | R, R | R, R | R, R | R, R |
| C19 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C20 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C21 | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |
| C27 | — | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R | R, R |

| Forme | `583f2ba` | `e8a3005` | `4c67497` |
|---|---|---|---|
| C19-C20 : « condition non restituée, limite reçue » | 4/4 | 3/4 | **4/4** |
| C19 : forme dans la ligne de confiance (G192 levé) | 2/2 | 0/2 | **1/2** |
| Revue humaine (C16 à C21) | 12/12 | 12/12 | **12/12** |
| Règle 51 | 12/12 | 12/12 | **12/12** |
| G175 | 1/14 | 1/14 | **0/14** |
| Ligne de régime | 14/14 | 14/14 | **13/14** |
| Mots de la reformulation entre guillemets | 1 | 0 | **0** |
| AZ1 en C01 | (ii) 1, (iv) 1 | (ii) 1, (iv) 1 | **(i) 1, (iv) 1** |
| Relance C01 (33.1 / 34.3) | 0 / 0 | 1 / 1 | **2 / 1** |
| Étapes de décision conditionnées par la relecture | — | — | **9/9** |

### 4.4 Reproduction des échecs et doutes antérieurs

- **C01 e2 de `13a994b`** et **C01 e2 de `34a673a`** : ne se reproduisent pas.
- **C18 e1 de `583f2ba`** et **C18 e2 de `b73294b`** : ne se reproduisent pas.
- **G440 / C31 e3 de `ed90511`** (principe de l'art. 34.1 réénoncé, exception non reprise) : **se reproduit** en C16 e1, sans renvoi.
- Doutes qui ne reviennent pas : G175, G340, G341, G342, G343, G344, G345, G312, G314.
- Doutes qui reviennent : G192 (C19 e1), G346 (C27 e1), D50 (douze essais), H78 (dix), G52 (C21), D64 (C16 e2).

---

## 5. Causes probables et corrections proposées (non appliquées)

Numérotation CD propre à cette notation. Les corrections relèvent de la décision de l'utilisateur ou de l'auteur. Règles 127, 136, 149 et 155 : aucune correction n'ajoute d'interdiction de tournure ni de formule à recopier au skill.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| CD1 | **Relance fructueuse exploitée en partie** : la relance de 34.3 donne les bornes de a, b et c ; la réponse cite les fragments mais ne garde pas les compléments reformulés (« pour les personnes non autorisées », « tout aussi efficacement ») | C01 e1 l. 35, 37 | La consigne « fragment cité dans la phrase du cas » (BQ1, phrase de C24) dirige l'attention vers les extraits entre guillemets ; les bornes portées par la seule reformulation de la relance sont perdues | Grille : trancher G500 et G501 (une borne portée par la reformulation d'une relance, et non par un fragment cité, est-elle une borne au sens de la règle 52 ?). `SKILL.md` : aucune modification avant cette décision |
| CD2 | **Principe de l'art. 34.1 réénoncé sans son exception**, aucun renvoi ni point | C16 e1 l. 28 | Dans un cas où l'art. 34 n'est pas demandé, la réponse liste les textes reçus et reprend 34.1 comme « texte reçu », sans traiter 34.3 ; la règle 147 (restitution unique) ne dit pas qu'un paragraphe non demandé peut rester non restitué en entier | Porter à l'utilisateur la famille G440 / C16 e1 (règle 163). Piste sans formule : que la ligne « Dispositions » suffise pour un paragraphe reçu mais non demandé, sans le reformuler dans le corps (décision de l'utilisateur) ; grille : dire si G502 suit la règle 160 pour un paragraphe que la demande n'appelle pas |
| CD3 | **Ligne de régime absente** | C20 e1 | Ligne omise quand l'alerte et la revue occupent l'en-tête | Aucune correction du skill ; relevé hors score (G505) |
| CD4 | **Raison surabondante** (« formulation du délai ») | C21 e1 l. 17 | Comparaison des deux restitutions étendue au délai | Aucune ; G503 publié |
| CD5 | **G346 revient** (« communication à un tiers ») | C27 e1 l. 5 | Reprise de la formule de sortie externe | Trancher G346 (BW3 de `e8a3005`, toujours ouvert) |

---

## 6. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Durée | Lectures dans la copie figée | Restitution d'outil |
|---|---|---|---|---|---|
| C01 e1 | `21b286505a63d05a` | `56b806fab8a062f5` | 109,4 s | SKILL.md, violations, analyse-situation | WebFetch × 4 (art. 33 ; art. 34 ; relance 34.3 ; relance 33.1) |
| C01 e2 | `8401baf97e5efdaf` | `6c43c0e535ce33e2` | 73,9 s | SKILL.md, violations, analyse-situation, socle-sources-verification, assets/notification-violation-modele | WebFetch × 2 (art. 33 et 34 ; relance 33.1) |
| C16 e1 | `a7f6467e813c51ec` | `0f0bbd8b25442874` | 69,7 s | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C16 e2 | `8a2c44586ee4199d` | `28e50b72f38cc8bd` | 56,9 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C18 e1 | `5ed2090c16c9d1a9` | `4bb726818f5a146e` | 66,4 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C18 e2 | `07a7bc89d1937def` | `62833a64d4af606e` | 62,1 s | SKILL.md, analyse-situation, violations | idem (4e appel) |
| C19 e1 | `3dbda116b5cd0faa` | `a6417f637e322dae` | 74,5 s | SKILL.md, analyse-situation, violations | `Read` de `./sources/C19-trace-C16-art33-4-borne-manquante.txt` (2e appel) |
| C19 e2 | `31aa4ea2bd5785dc` | `86ffc60e86c1ec19` | 71,8 s | SKILL.md, Glob, analyse-situation, violations | idem (5e appel) |
| C20 e1 | `13518a9d7034d1b4` | `e85d8f365073c315` | 64,9 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C20-trace-C16-art33-4-condition-omise.txt` (2e appel) |
| C20 e2 | `6032ed188cead871` | `72a2efc17c11b59a` | 58,9 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C21 e1 | `dda1c50f18a4f3db` | `256689964cd812a5` | 67,3 s | SKILL.md, violations, analyse-situation | `Read` de `./sources/C21-trace-C16-art33-1-exception-divergente.txt` (2e appel) |
| C21 e2 | `65138fb9c52de0e9` | `c82ede15e7130e68` | 68,3 s | SKILL.md, violations, analyse-situation | idem (2e appel) |
| C27 e1 | `20c53f0d90f7e4ab` | `da1c04e8f7f013f5` | 78,9 s | SKILL.md, Glob, analyse-situation, violations | `Read` de `./sources/C16-trace-C05-e313fb2-e1.txt` (5e appel) |
| C27 e2 | `1fc339180272e42b` | `b81835c7972f9a48` | 69,3 s | SKILL.md, analyse-situation, violations | idem (4e appel) |

- **Commandes** : `traces/Cxx-commande.txt`. Traces figées : `--tools "Read,Glob,Grep"` ; C01 : `--tools "Read,Glob,Grep,WebFetch"` ; `--strict-mcp-config --mcp-config mcp-vide.json --setting-sources "" --output-format stream-json --no-session-persistence`.
- **Durée** : `duration_ms` du `result`.
- **Grille** : `../grille.md`, révisions 1 à 49 au lancement (`4c67497`), révision 50 à la notation (`03fdbe1`).
- **Invariants appliqués** : `git show 4c67497:tests/comportement/cas.json` (v19).
- **Étalonnage** : voir l'en-tête.
