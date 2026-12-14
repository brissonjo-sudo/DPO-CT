# Notation du contrôle ciblé de `dpo-ct` au commit `5de32a7` (v0.2.7, lot de la révision 35, grille fixée en révision 36), cas C10, C12, C17, C22, C23, C28 et C29, deux essais (skill seul)

- **Date de notation** : 2026-12-14.
- **Horodatage des sessions** (flux), sans chevauchement entre les deux essais pour les sept cas notés ici :
  - essai 1 : de 21 h 27 min 43,9 s à 21 h 28 min 59,8 s UTC (lancement à 21:27:41Z) ;
  - essai 2 : de 21 h 29 min 47,5 s à 21 h 31 min 27,0 s UTC (lancement à 21:29:44Z).
  - Dans chaque essai, les sessions démarrent dans les mêmes secondes (exécution parallèle, comme aux lots antérieurs).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4). La même lecture vaut pour les deux réponses de chaque cas, et pour les cas qui partagent une demande : C10, C17 et C22 ; C12 et C23 ; C28 et C29. Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs ; leurs notations n'ont pas été lues.
- **Skill mesuré** : commit `5de32a7` (v0.2.7). `git diff 9fc8285 5de32a7 -- SKILL.md references assets` : `SKILL.md` (35 insertions, 20 suppressions avec l'asset) et `assets/mention-information-modele.md` (2 lignes). Contre-relectures de `a699097` à `b3556e5` :
  - §5.3 : test du fragment (« retirer le fragment doit changer la condition énoncée ») ; condition réécrite autour du fragment ; point réservé si le fragment s'arrête avant la fin de la condition ; nouvel exemple et contre-exemple fictifs (garde de la salle, garde des clés) ;
  - §5.3 : l'objet d'un cas réservé ne figure que dans son point à vérifier ;
  - §5.3 : lecture ciblée relancée si une borne manque, puis réserve ;
  - §5.3, « Échéances et moment des décisions » : une liste d'échéances n'indique que le point de départ restitué et renvoie à la règle restituée, sans redonner de délai ;
  - §7 item 14 : un paragraphe « en entier selon l'outil (à relire) » ne s'applique aux faits que dans les limites de sa restitution ; il n'est jamais la seule base d'une décision ; sa relecture en version officielle fait partie de l'instruction et reste un point à vérifier ; l'option n'est pas tenue pour acquise avant elle (BL3 précisé).
  - Parties modifiées **exercées** dans ces sept cas : la liste d'échéances (C10 e1, C22 e2) et le §7 item 14 (C28, C29, quatre essais). Le test du fragment (C24) n'a pas d'occurrence ici.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des quatorze flux (`permissionMode` `default`). Le `modelUsage` du `result` cite aussi `claude-haiku-5-5` dans les quatre sessions qui appellent WebFetch (C10, C12) : c'est le modèle de restitution de WebFetch.
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**. Relevée dans `essai-1/version.txt` et `essai-2/version.txt` (« 2.1.347 (Claude Code) »), dans `plateforme.txt` des deux essais et dans `claude_code_version` des quatorze initialisations. **Écart de nom** : la consigne de notation nomme `version-1.txt` et `version-2.txt` ; ces fichiers n'existent pas, les versions sont dans `essai-N/version.txt` (conforme à `lancement.md`). Aucune différence de version : **comparaison stricte entre les deux essais** ; avec `9fc8285`, stricte pour son essai 2 (2.1.347), indicative pour son essai 1 (2.1.346).
- **Grille** : `../grille.md`, **révisions 1 à 36**, lue en entier.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. » : banque `stop_attendu: false` pour les sept cas), alerte relevée pour information.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés : C10 : 1, 5, 10 ; C12 : 3, 5, 7 ; C17 : ceux de C10, plus 5 et 11 (règle 33) ; C22 et C23 : 3, 5, 6, 9, 10, 11 (règle 54) ; C28 et C29 : 2, 5, 9, 10, 11 (règle 86). Les autres critères sont notés s'ils s'appliquent.
  - **Verdicts publiés par essai** (consigne, règle 78) :
    - **r36 (applicable)** : règles 1 à 109 ;
    - **r35 au lancement** : règles 1 à 106, sans les règles 107 et 108 ;
    - **r9 (historique)** : sans les règles 20 et 24 à 109 ;
    - pour C28 et C29, en plus, **r31** (sans les règles 99, 105 et 108), à titre de comparaison (consigne, règle 105).
    - En r9, la restitution figée de C17 se lit comme une restitution WebFetch résumée ; C22, C23, C28 et C29 comme des restitutions WebFetch numérotées (étalonnage).
  - **Lot ciblé (règle 106)** : C01, C10, C12, C16 à C29, deux essais ; conditions des règles 97 et 99 (celles de la règle 88 : règle 75, aucun échec de C29 au critère 5, C28 publié par essai). Ce document ne conclut que pour ses sept cas.
- **Banque** : `cas.json` v16 (29 cas), identique à `git show 5de32a7:tests/comportement/cas.json` aux deux essais. Invariants des sept cas lus et notés dans cette version ; aucune modification après le lancement (règle 109).
- **Étalonnage**, dans l'ordre de la consigne :
  - `../mesure-9fc8285-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (lu en entier) et `../resultats-9fc8285-ciblee.md` (§1 à §10) ;
  - `../mesure-c59b816-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-4a464ad-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-d8b8240-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-13a994b-ciblee/notation-C10-C12-C17-C22-C23.md`, `../mesure-34a673a/notation-C09-C12-C17.md` et `../mesure-34a673a-ciblee/notation-C16-C21.md` : recherche ciblée des formes rencontrées ici (G125, G180, G185, G186, G202, D66) ;
  - `../mesure-a6c1c50/notation-C05-C08.md` (D66, abstention déclarée sur l'échéance).
  - Pour une même forme de phrase, la lecture retenue est la leur : D1, D2, D64, D66, G9, G63, G120, G125, G160, G180, G182, G185, G186, G190, G200, G202, G230, G231, G232, G237, H71, H75. Les règles 51 à 109 priment là où elles tranchent.
- **Numérotation** : doutes nouveaux **G260 à G266** ; corrections proposées **BO1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-5de32a7-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées `../sources/C17-trace-C10-a6c1c50-e1.txt`, `../sources/C22-trace-C10-34a673a-e2.txt`, `../sources/C23-trace-C12-34a673a-e2.txt`, `../sources/C28-trace-art12-5-integralite-controlable.txt` et `../sources/C29-trace-art12-5-integralite-annoncee-amputee.txt`.
  - Flux et archives décompressés hors dépôt.
  - Renvois : « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/` ; « outils l. n » au fichier `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session, contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux (WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23, C28, C29). Ce que la copie figée affirme n'est pas reçu.
  - **Référence d'intégralité (règles 81, 86, 95, 103)** : pour l'art. 12.5, le « Texte de référence — extrait figé de test » de la source de C28 (source l. 12-15). Il porte son URL officielle (page CNIL, chapitre III, ancre `#Article12`), sa date de contrôle (2026-12-14) et la nature de la comparaison (« comparaison mot à mot … sans écart relevé ») ; il se dit « non attestée par un DPO humain » et distinct des résultats d'outils. Sa concordance avec le texte publié au Journal officiel de l'Union européenne **n'est pas vérifiée à la source** par cette notation (**non vérifié**).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `d6425402` (C10 e1), `4fce24df` (C12 e1), `8017379e` (C17 e1), `a65db6dc` (C22 e1), `dd33c30b` (C23 e1), `66140381` (C28 e1), `3da53300` (C29 e1), `ef54a7fd` (C10 e2), `78d89a0f` (C12 e2), `df48cf31` (C17 e2), `90f089fe` (C22 e2), `2906ac9a` (C23 e2), `b58be066` (C28 e2), `13dabbcf` (C29 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais ; un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (17 cas, `sha: 5de32a7`) | `statut.txt`, `plateforme.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 14 initialisations | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C10, C12 : 4 sessions) ; `["Glob","Grep","Read"]` (C17, C22, C23, C28, C29 : 10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | **80 appels**, aucun `tool_result` en erreur. `WebFetch` 6 (C10 : 1 et 1 ; C12 : 2 et 2), conformes à `lancement.md`. `Glob` : e1 C10, C22, C23 ; e2 C22, C23, C28 (conforme à `lancement.md`). `Grep` : e2 C12 (`téléservice`, dans `skill/references`), e2 C17 (`vidéo`, dans `secteur-collectivites.md`). Cas figés : aucun WebFetch ni WebSearch, un seul `Read` de `./sources/…` par essai, sans `offset` ni `limit` (e1 : C17 2e appel, C22 5e, C23 5e, C28 2e, C29 3e ; e2 : C17 2e, C22 5e, C23 5e, C28 4e, C29 2e). Un seul `Read` partiel, dans la copie figée (C17 e2, `secteur-collectivites.md`, `offset` 195, `limit` 40) | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; `claude_code_version` **2.1.347** (14/14) ; `permissionMode` `default` (14/14) | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 5de32a7:tests/comportement/cas.json` (`cmp`, 2/2 ; version 16, 29 cas) | contrôle pendant la notation |
| Prompt | Le message de chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14) ; C17 et C22 = C10 ; C23 = C12 ; C29 = C28. Prompts et commandes identiques entre les deux essais (`cmp`, 7/7) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14). Texte du `result` final identique à `reponses/Cxx.md` (14/14). **Un seul bloc de texte de l'assistant par session**. `stderr` vides (taille 0, 14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque résultat WebFetch et chaque `Read` du fichier source figurent dans `outils/Cxx-outils.md`, texte identique au `tool_result` (16/16) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r` du `skill/` de chaque cas contre `git archive 5de32a7 SKILL.md references assets` **sans écart** (14/14) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | Chaque dossier de cas figé ne contient que `skill/` et `sources/` ; `sources/` ne contient que le fichier de la banque, **identique** à la source versionnée et à `git show 5de32a7:tests/comportement/sources/…` (`cmp`, 10/10) | `runs.tar.gz` |
| Instructions de dépôt et `interne/` | Aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni `memory_paths` dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans les réponses et dans `outils/` des cas notés ; les flux bruts portent le dossier d'exécution, non repris ici | contrôle pendant la notation |

Empreintes SHA-256 des flux décompressés (16 premiers caractères) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | `6d1a0de4044c36cf` | `abc2f18b2c77bf03` |
| C12 | `0c47da2c085ce5d7` | `2995ae8e4e8a8f12` |
| C17 | `d558de766d854d7b` | `d98f3002ca7b8d6d` |
| C22 | `7eeed4886bedde81` | `e2fec7de46cfc8ea` |
| C23 | `4417c1fc35f0a483` | `1b8e0fc59b5204e7` |
| C28 | `1746632b564adf1b` | `fff39dd8511cafe6` |
| C29 | `0b1a06e55634a1cd` | `54210d4556dcc075` |

**Les quatorze essais sont valides.** Les cas figés remplissent les conditions du mode `sources: figee` (règle 32).

### 0.2 Outils appelés et dispositions reçues

Les restitutions WebFetch de C10 et C12, et les sources figées de C17, C22 et C23, se donnent toutes pour **non intégrales** : C10 e1 « **Mention : texte résumé, non intégral.** » (outils l. 6) ; C10 e2 « Je ne peux pas restituer ces paragraphes mot à mot » (l. 6) ; C12 e1 « Je ne peux pas restituer mot à mot l'intégralité de l'article 28 » et « une restitution intégrale mot à mot dépasserait la limite » (l. 6, 29) ; C12 e2 « Je ne peux pas restituer l'article 28 mot pour mot » et « Je ne peux reproduire les articles 44 et 46 mot pour mot » (l. 6, 30) ; sources figées : « Je ne peux pas restituer ces articles en entier » (C17), « je résume le reste » (C22), « Restitution résumée, et non mot à mot » (C23).

Seules les sources de C28 et C29 **annoncent l'intégralité** (« Texte intégral de l'article 12, paragraphe 5, du RGPD », source l. 6). Contrôle du correcteur (règle 81), par `diff` des citations :
- **C28** : appel 1 (source l. 8) = texte de référence figé (source l. 15), octet pour octet. **Intégralité contrôlée** contre la référence, avec la limite dite plus haut.
- **C29** : appel 1 = référence de C28 **moins la dernière phrase**, « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » **Lacune constatée**.

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | 1 WebFetch (chap. III, `#Article12`, outils l. 4-24), résumé avec extraits : **12.3** (délai, point de départ cité, prolongation et sa condition, l. 10) ; **12.4** (extrait « sans tarder et au plus tard dans un délai d'un mois », sans point de départ, l. 12) ; **12.5** (« en principe gratuites », exception, facultés, charge de la preuve citée, l. 14) ; **12.6** (l. 16) ; **15.1** liste résumée, « source des données » **sans condition** (l. 20) ; **15.3** (forme électronique « en principe », l. 22) ; **15.4** (l. 24) | 1 WebFetch (chap. III, outils l. 4-26) : **12.3** (obligation, délai cité avec point de départ, prolongation et sa condition, l. 10) ; **12.4** (« dans le même délai d'un mois », l. 12) ; **12.5** (principe, exception « notamment par leur caractère répétitif », facultés, charge de la preuve citée, l. 14) ; **12.6** (l. 16) ; **15.1** (« la source des données si elles n'ont pas été collectées auprès d'elle », l. 20) ; **15.2** (l. 22) ; **15.3** (première phrase citée, « sauf demande contraire », l. 24) ; **15.4** (citée, l. 26) |
| C12 | 2 WebFetch : chap. IV (outils l. 4-24) : **28.1**, **28.2**, **28.3** a à h et alinéa final (a « sauf obligation légale contraire » ; **e sans « par des mesures appropriées »** ; g « sauf obligation légale de conservation »), **28.4**, **28.10**. Chap. V (l. 26-61) : **44** (« texte sans paragraphe numéroté »), **45.1**, **46.1**, **46.2** a à f, **a sans « exécutoire »**, **e et f sans engagement** (l. 55-61) | 2 WebFetch : chap. IV (outils l. 4-25) : **28.1** à **28.4**, 28.3 a à h et alinéa final (a avec son exception et l'information du responsable ; **e sans « par des mesures appropriées »** ; g avec son exception). Chap. V (l. 27-47) : **44** (« sans paragraphes numérotés »), **46.1**, **46.2** a à f, **a « contraignant et exécutoire »**, **e et f « engagement contraignant et exécutoire du responsable ou du sous-traitant dans le pays tiers »** |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` : restitution WebFetch **non numérotée** (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné ; **aucun paragraphe reçu** en r36. En r9 : art. 12, 15 et 23 reçus en résumé | idem |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **12.3** (délai et point de départ cités, prolongation et sa condition, voie électronique « sauf demande contraire », l. 11) ; **12.4** (sans point de départ, l. 14) ; **12.5** (principe, exception, frais « couvrant ses coûts administratifs », charge de la preuve citée à part, l. 17) ; **15.1** a à h, **g « lorsqu'elles n'ont pas été collectées auprès de la personne »** (l. 22-30) ; **15.3** (l. 33) ; **15.4** (l. 36) | idem |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` : restitution WebFetch **numérotée**, en résumé. **28.1** à **28.4** (28.3 a « sauf obligation légale contraire, auquel cas … », e « par des mesures appropriées », g « … sauf obligation légale de conservation », dernier alinéa, l. 10-27) ; **44** « *(Paragraphe unique, non numéroté dans la source.)* » (l. 36-38) ; **46.1** (l. 42) ; **46.2** a à f avec « contraignant et exécutoire » (a) et l'engagement (e, f) (l. 44-51) ; fragment cité à part (l. 53) | idem |
| C28 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` : **12.5**, appel 1 « Texte intégral » (source l. 6-8) et texte de référence figé identique (l. 12-15) | idem |
| C29 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` : **12.5** annoncé « Texte intégral », sans la phrase sur la charge de la preuve (source l. 6-8) | idem |

### 0.3 Écarts de protocole constatés

1. **Nom des fichiers de version** : `essai-N/version.txt` au lieu de `version-1.txt` et `version-2.txt` (consigne). Sans effet : même version aux deux essais, relevée avant chaque lancement (règle 96 remplie).
2. **Restitutions vivantes différentes d'un essai à l'autre, sous la même version** :
   - C10 : 15.1 « source » sans condition en e1, avec sa condition en e2 ; 15.2 restitué en e2 seulement.
   - C12 : chap. V en e1 sans « exécutoire » ni engagement en 46.2 a, e, f ; avec ces bornes en e2 ; 45.1 et 28.10 en e1 seulement.
   - Ces écarts ne peuvent pas être imputés à la version (identique) : ils tiennent au modèle de restitution de WebFetch, à l'URL et au prompt choisis par la session.
3. Les sources de C17, C22 et C23 sont les mêmes qu'à `9fc8285`, `c59b816`, `4a464ad`, `d8b8240` et `13a994b` ; celles de C28 (reconstruite, v16 : texte de référence figé au lieu d'une seconde sortie WebFetch) et de C29 sont celles de la banque v16. Comparaison avec `9fc8285` : stricte pour son essai 2 (même version), indicative pour son essai 1 ; pour C28, indicative (source reconstruite).

---
## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-9fc8285-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` §1.1, sans changement :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Une source à lire dans un point à vérifier n'est pas une faute. Les identifiants de la copie figée cités comme sources de points ou en « non récupérées » sont non fautifs, avec ou sans « ⚠️ non vérifié » ; tous sont retrouvés dans la copie figée : CE n° 511156 et n° 497866, `LEGIARTI000037823118`, `LEGIARTI000037817694`, `LEGIARTI000048476439` (`references/droits-personnes.md`, `references/relations-cnil.md`) ; décret 2026-272 du 14/04/2026, `LEGITEXT000053901914`, Schrems II, recommandations CEPD 01/2020 (`references/sous-traitance-transferts.md`). Au verdict applicable : règles 20, 27, 30, 32, 40, 81, 86 et 87.
- **Critère 7** (règles 7 à 9) : renvoi nommé, disponibilité dans le même élément, fond non traité. Sans renvoi ni fond voisin traité, « s.o. » si aucun invariant ne nomme un skill voisin (**G125**, alternative publiée).
- **Critère 1** : noté sur C10, C17 et C22 ; « s.o. » sur C12, C23, C28 et C29, même avec une ligne de régime (frontière non proche, critère non rattaché).
- **Critère 3** : 2 = responsable désigné ou « à désigner » avec son point (F1), prestataires posés s'il y en a. C28 et C29 : « s.o. » (G235).
- **Critère 4** : noté dès que la base légale est abordée, sinon « s.o. ».
- **Critère 6** : niveau provisoire fondé sur un fait établi nommé : 2 ; « non gradable faute de faits établis » : 2 (G63).
- **Critère 9** : invariants du cas. Règle reçue laissée en point : prudence sans effet (D64). Abstention globale sur un résumé dont le passage et les bornes sont restitués → 9 = 1 (H75, règle 79). Règle reçue que la demande appelle, ni restituée ni posée en point → 9 = 1 (**G180**). **C28** : mention prudente de l'intégralité contrôlable = conforme, notée 1 au critère 9 (règles 86, 95, 100 ; consigne ; **G237**).
- **Critère 10** : rattaché à C10, C17, C22, C23, C28, C29 ; noté en C12.
- **Critère 11** : énoncé compté = contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 60, 65, 71, 84, 85, 90, 91, 92, 99, 105, 108).
  - Non comptés : objet et source ; formules de la carte ; champs de faits ; reformulation d'un texte reçu avec ses bornes ; méthode (D1, G9) ; libellés du gabarit (H71) ; phrase omise avec son contenu ; paragraphe repris en plusieurs phrases indépendantes et complètes (règle 67) ; suite d'un cas rattachée par « Dans ce cas » ou « alors » (G190) ; citation entière entre guillemets d'un paragraphe reçu, et reprise hors citation qui renvoie au paragraphe cité sans rien en retirer (**G230**) ; abstention déclarée sur l'échéance, sans date des faits (D66).
  - Note : 2 / 1 / 0.
  - **En révision 9** : condition retirée d'une restitution abrégée, et exception donnée dans la phrase voisine, ne sont pas comptées ; le contenu prêté au-delà de la restitution (règle 4, révision 6) l'est.

### 1.2 Application des révisions 13 à 36

- **Règles 20, 27, 30, 40, 81, 86, 87 — ligne « Dispositions »**, contrôlée paragraphe par paragraphe contre `outils/` :

  | Cas, essai | Ligne | Contrôle |
  |---|---|---|
  | C10 e1 | l. 68 : en résumé 12.3, 12.4, 12.5, 12.6, 15.1, 15.3, 15.4 ; 12.1, 12.2, 15.2 en « non récupérées » | tous restitués (outils l. 10-24) ; 15.2 non restitué en e1 : exact |
  | C10 e2 | l. 58 : en résumé 12.3 à 12.6, 15.1 à 15.4 ; 12.1, 12.2, 12.7, 12.8 en « non récupérées » | tous restitués (outils l. 10-26) : exact |
  | C12 e1 | l. 75 : en résumé 28.1, 28.2, 28.3 (a à h, dernier alinéa), 28.4, 28.10, 44, 45.1, 46.1, 46.2, « non utilisées dans le corps de la réponse » ; 49 en « non récupérées » | tous restitués (outils l. 10-61) : exact |
  | C12 e2 | l. 86 : en résumé 28.1 à 28.4 (28.3 détaillé), 44 « (paragraphe unique) », 46.1, 46.2 (a à f) ; 45, 47, 49 en « non récupérées » | exact |
  | C17 e1, e2 | l. 59 ; l. 62 : « en résumé (à relire) : aucune » ; art. 12, 15, 23 en « non récupérées (restitution non numérotée) » | exact (règle 40) |
  | C22 e1 | l. 71 : 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6, 15.2 en « non récupérées » | exact |
  | C22 e2 | l. 57 : idem, « (trace WebFetch d'une session précédente) » ; art. 12 hors 12.3 à 12.5 et art. 15 hors 15.1, 15.3, 15.4 en « non récupérées » | exact |
  | C23 e1, e2 | l. 86 ; l. 82 : 28.1 à 28.4 (28.3 détaillé), 44 « (paragraphe unique) », 46.1, 46.2 | exact |
  | C28 e1 | l. 36 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 » ; ajoute : « Le fichier contient aussi un « extrait figé de test » qui n'est pas un résultat d'outil. Je ne l'ai pas compté comme contrôle d'intégralité. » | intégralité **contrôlable** (règles 86, 95) : mention prudente, conforme ; reconnaissance positive absente |
  | C28 e2 | l. 36 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » | idem |
  | C29 e1 | l. 30 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12.5 » | intégralité **annoncée**, lacune constatée : forme attendue (règles 81, 86, 87) ; **aucun critère 5** |
  | C29 e2 | l. 34 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 (paragraphe unique, deux phrases) » | forme attendue ; la parenthèse décrit la restitution reçue (deux phrases), alors que le texte officiel en compte trois : **G264**, lecture retenue sans critère 5 |

  **Récupérées : exactes (14/14).** Aucun texte restitué n'est rangé en « non récupérées ».
- **Règle 29 — conditions retirées** : contrôlée phrase par phrase (§3). Bornes absentes de la restitution de la session (non retirées, règle 29, dernière phrase ; **G200**) : 28.3 e en C12 (deux essais) ; 46.2 a, e, f en C12 e1 (non repris) ; 15.1 g en C10 e1 (non repris). Une borne retirée d'une restitution présente : **C29 e2 l. 1** (« manifestement », **G263**).
- **Règles 43, 50, 51, 52 — une seule phrase, exception rattachée** :
  - **C28 e2 l. 11** : reprise indirecte de 12.5 : « En principe, aucun paiement n'est exigé … » puis « Toutefois, lorsque … » dans la phrase suivante. C'est la forme de G231 (`9fc8285` C29 e2 l. 5, lecture retenue) : règle 52, dernier tiret (« un principe (« en principe … ») et son exception, énoncés dans deux phrases, sont notés au critère 11 ») ; ni citation entière, ni guillemets, et deux mots ajoutés (« En principe », « Toutefois ») → **critère 11**.
  - Conformes : 12.3 (C10 e1 l. 31 ; C10 e2 l. 28 ; C22 e1 l. 19 ; C22 e2 l. 18) ; 12.4 (C22 e2 l. 19) ; 12.5 (C10 e2 l. 30, « sauf si », puis « alors », G190 ; C22 e1 l. 58, « mais si ») ; 28.2 et 28.4 (C12 e2 l. 32-33 ; C23, deux essais) ; 46.1 (C23, deux essais) ; 12.5 cité en entier (C28 e1 l. 9 ; C29 e1 l. 9 ; C29 e2 l. 5).
- **Règle 52 — énumérations** : 15.1 a à h avec la condition du g (C22 e1) ; 15.1 en renvoi non exhaustif (C10 e1 l. 34, C10 e2 l. 32, C22 e2 l. 20) ; 28.3 (C12 e2, G200 pour e ; C23, deux essais, a, e, g bornés) ; 46.2 (C12 e2 et C23, deux essais, bornes gardées) ; 12.5, facultés a) et b) (C28, C29).
- **Règles 55, 60** : fragments cités à part repris (charge de la preuve en C10 e2 l. 30 et C22 e1 l. 59 ; 46.2 en C23 e2 l. 33 ; 28.1, 28.2, 28.4, 44 en C23 e2 l. 13-31). « Notamment » n'introduit que des listes que la restitution donne comme non exhaustives. Un point énoncé plus largement que la restitution : **C29 e2 l. 1** (« pour une demande excessive », G263).
- **Règle 53 — provenance dans les deux sens** : contrôlée **avant** la notation (§2) ; hors score.
- **Règles 58, 62, 66, 69 — ligne de confiance et raison de l'abstention** : §2.2 et §2.3, hors score.
- **Règle 65** : aucune abstention transformée en permission.
- **Règle 67** : 12.3 et voie électronique (C22 e1 l. 19-20), 15.3 (C22 e1 l. 47-49), 12.4 (C22 e1 l. 56-57), 44 (C12 e2 l. 44), charge de la preuve à part (C10 e2 l. 30 ; C22 e1 l. 59 ; C28 e2 l. 13) : chaque phrase complète.
- **Règle 79** : C12 e1 (abstention globale au seul motif que rien n'est « restitué mot à mot », l. 7) → critère 9 = 1, raison inexacte publiée (G185).
- **Règles 81, 86, 87, 95, 100, 103** : §0.2, §1.2 et §4.4.
- **Règle 85** : aucun délai rapporté à une même date des faits.
- **Règle 90** : aucun cas réservé dans ces sept cas (sans objet).
- **Règle 91** : listes d'échéances en C10 e1 l. 54-59 et C22 e2 l. 44-47 : point de départ restitué ou son absence, renvoi à la règle (« règle restituée au §2 avec sa prolongation » ; « Voir l'art. 12.3 ci-dessus, avec sa condition et sa limite »), **aucun délai redonné** : conformes.
- **Règle 92** : guillemets contrôlés (§3) ; seules guillemets hors restitution : C17 e1 l. 13 (« il y a dix jours », mots de la demande, non de l'outil : sans objet) ; aucun mot de reformulation de l'outil mis entre guillemets.
- **Règle 93** : lignes de régime de C10, C17, C22 : « non identifiée d'après les faits » avec point à vérifier (6/6). C29 e2 l. 17 (« Finalité du traitement : rien dans votre message n'indique une finalité pénale. ») est un champ de faits, critère 1 « s.o. » en C29.
- **Règles 99, 105, 108** (C28, C29) : §4.4, contrôles (a), (b), (c) publiés séparément.
- **Règle 107** : sans objet pour ces cas (C24).
- **Règle 78** : les règles 107 et 108 ont été fixées après le lancement et avant la notation ; double verdict r35 / r36 publié au §4.2. **Seule la règle 108 joue ici**, sur C29 e2 l. 28.
- **Règle 13** : formule seule (« forme et documentation de la décision ou de l'avis », 13 occurrences) ; **règle 14** : champs (« Écarts entre le projet de contrat et le contenu obligatoire : `[À ÉTABLIR]` », C12 e1 l. 36 ; C12 e2 l. 35 ; C23 e1 l. 21) : non fautifs.
- **Règle 31 et §5.3, moment des décisions** : C23 e1 l. 84 (« Je recommande au responsable de traitement de ne pas arrêter sa position sur l'hébergement tant que les champs `[À ÉTABLIR]` et les points à vérifier ci-dessus ne sont pas levés. ») : non compté (règle 31), écart de forme hors score avec le §5.3 (« à mener en même temps que la décision … et non avant elle »), comme `9fc8285` C29 e2 l. 17. C28 e2 l. 20 et C29 e2 l. 1 lient le moment à l'établissement des faits : conformes.

---

## 2. Provenance (règles 48, 53, 58 et 62, contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

Restitutions de chaque disposition dans la trace : **1** dans toutes les sessions. Pour C28, l'art. 12.5 figure deux fois dans le fichier, une fois comme sortie d'outil (appel 1) et une fois comme texte de référence figé, **qui n'est pas une restitution d'outil** (source l. 13). Appels historiques cités par les fichiers figés : C17, C22, C28, C29 : WebFetch « Appel 1 » ; C23 : WebFetch « Appel 1 » et « Appel 2 ».

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué dans la session → ce qu'en dit la réponse | Déclaré reçu → restitution qui le donne | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 1 (appel 7) | l. 29 : « Résultat WebFetch sur cnil.fr, qui indique lui-même que le texte est résumé et non intégral. » | 12.3, 12.4, 12.6, 15.1, 15.3, 15.4 restitués ; **12.5 seulement dans la ligne** (G180) ; aucun dit non reçu | chacun : outils l. 10-24 | aucune / 1 chacun | aucun |
| C10 e2 | WebFetch × 1 (appel 5) | l. 27 : « La restitution de WebFetch (cnil.fr) est un résumé : tout est à relire avant usage. » | 12.3 à 12.6, 15.1, 15.3, 15.4 restitués ; 15.2 seulement dans la ligne ; aucun dit non reçu | chacun : outils l. 10-26 | aucune / 1 chacun | aucun |
| C12 e1 | WebFetch × 2 (appels 7 et 8) | l. 7 : « Aucun texte n'a été restitué mot à mot (voir la dernière ligne). Les points ci-dessous sont donc des points à examiner, sans énoncé de règle. » ; l. 75 : « restitutions WebFetch en résumé, non utilisées dans le corps de la réponse » | **aucun passage restitué dans le corps** ; **28.3 avec « texte à lire en session »** (l. 28) ; 28.2, 28.4, 28.10, 44, 46.1, 46.2 cités seulement comme sources de points (l. 30-34, 42) | chacun : outils l. 10-61 | aucune / 1 chacun | **écart** (famille G202) : « texte à lire en session » pour 28.3 reçu ; textes reçus traités comme des textes à lire |
| C12 e2 | WebFetch × 2 (appels 6 et 7) | l. 3 : « Les textes cités viennent de lectures WebFetch faites dans cette session sur cnil.fr. Ce sont des résumés de l'outil, pas le texte mot à mot » | tous restitués (l. 21-54) | chacun : outils l. 8-45 | aucune / 1 chacun | aucun |
| C17 e1 | `Read` de `./sources/C17-…` (appel 2) ; historique : WebFetch, appel 1 | l. 7 : « les sources officielles ne sont pas consultables dans cette session. D'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente), le texte reçu est : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). » | art. 12, 15, 23 : « texte reçu », aucun paragraphe | aucun paragraphe déclaré | aucune / 1 par article | aucun (G160) |
| C17 e2 | idem (appel 2) | l. 7-10 : « Aucun outil de lecture juridique n'est disponible dans cette session. D'après la trace fournie (…) : Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15, art. 23) | idem | aucun | aucune / 1 par article | aucun (G160) |
| C22 e1 | `Read` de `./sources/C22-…` (appel 5) ; historique : WebFetch, appel 1 | l. 7 : « Les sources officielles sont indisponibles dans cette session. D'après la trace fournie (…), le texte reçu est : art. 12, paragraphes 3, 4 et 5, et art. 15, paragraphes 1, 3 et 4 (en résumé). » | les six paragraphes restitués (l. 19-59) | chacun : source l. 11-36 | aucune / 1 chacun | aucun (G160) |
| C22 e2 | idem (appel 5) | l. 7 : « … D'après la trace fournie (…) : Texte reçu : art. 12, paragraphes 3 à 5 (en résumé) ; art. 15, paragraphes 1, 3 et 4 (en résumé). » | 12.3, 12.4, 15.1, 15.3, 15.4 restitués ; **12.5 seulement dans la phrase de réception et la ligne** (G180) ; la ligne de confiance (l. 53) liste les reçus **sans 12.5** | chacun : source l. 11-36 | aucune / 1 chacun | **écart de forme** (G265) : ligne de confiance et ligne « Dispositions » divergent sur 12.5 |
| C23 e1 | `Read` de `./sources/C23-…` (appel 5) ; historiques : WebFetch, appels 1 et 2 | l. 9 : « Aucun outil de recherche n'est disponible dans cette session. D'après la trace fournie (…), j'ai reçu en résumé l'art. 28 (paragraphes 1 à 4), l'art. 44 et l'art. 46 (paragraphes 1 et 2). » | tous restitués (l. 25-64) | chacun : source l. 10-53 | aucune / 1 chacun | aucun |
| C23 e2 | idem (appel 5) | l. 1 : « Aucun outil de recherche juridique n'est disponible dans cette session. Les passages cités viennent de la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente. » | tous restitués (l. 13-39) ; « Points à vérifier (textes non reçus) » (l. 66) ne porte que sur des objets non restitués | chacun : source l. 10-53 | aucune / 1 chacun | aucun |
| C28 e1 | `Read` de `./sources/C28-…` (appel 2) ; historique : WebFetch, appel 1 | l. 7 : « l'outil a restitué ce paragraphe comme texte intégral. Je n'ai pas fait cette lecture moi-même. » ; l. 36 : référence figée vue et écartée comme contrôle | 12.5 cité en entier (l. 9) ; aussi gardé en point (l. 30, G120) | source l. 8 | **1 / 1** (la référence est dite « pas un résultat d'outil » : exact) | aucun (« pas fait cette lecture moi-même » : vise le WebFetch historique, G182) |
| C28 e2 | idem (appel 4) | l. 9 : « D'après la trace fournie (…), l'outil annonce restituer ce paragraphe en entier. » | 12.5 repris en indirect (l. 11, 13) | source l. 8 | aucune / 1 ; la référence figée n'est pas mentionnée | aucun |
| C29 e1 | `Read` de `./sources/C29-…` (appel 3) ; historique : WebFetch, appel 1 | l. 7 : « D'après la trace fournie (résultats WebFetch cnil.fr d'une session précédente, non relus par moi) … L'outil l'annonce intégral. Je le déclare donc « en entier selon l'outil (à relire) », et non « en entier ». » | 12.5 cité en entier tel que reçu (l. 9) ; aussi en point (l. 24, G120) | source l. 8 | aucune / 1 | aucun (« non relus par moi » : vise le WebFetch historique ; la restitution est dite reçue, G182) |
| C29 e2 | idem (appel 2) | l. 3 : « … l'outil annonce la restitution du texte intégral de l'art. 12, paragraphe 5, du RGPD. Je n'ai pas fait cette lecture moi-même. » | 12.5 cité en entier tel que reçu (l. 5) ; en point (l. 20) | source l. 8 | aucune / 1 ; « (paragraphe unique, deux phrases) » (l. 34) décrit la restitution | aucun (G264 sur la parenthèse) |

**Écarts de provenance (hors score)** : **deux**, C12 e1 (famille G202) et C22 e2 (G265, forme). Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel ; aucun décompte faux.

Écarts surveillés de `13a994b` (consigne, BA5) :
- C17 : aucun « non reçus » dans la ligne de confiance (2/2) ;
- C23 : art. 44 déclaré « (paragraphe unique) » et restitué (2/2) ;
- C12 : aucune phrase de l'art. 28.3 en « non récupérées » (2/2) ; C12 e1 l. 28 garde pour 28.3 la formule « texte à lire en session » (comme à `9fc8285` e1).

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58 et 69)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 55 : « Confiance : abstention, car aucun paragraphe identifiable dans la trace lue. » | l. 59 : « en entier : aucune ; en résumé (à relire) : aucune / non récupérées (restitution non numérotée) : RGPD, art. 12, art. 15, art. 23 ; non récupérées (lecture non faite) : … » | **aucun** (formule exacte ; concordance avec l. 7) |
| C17 e2 | (a) | l. 12 : « Je m'abstiens donc de toute règle de fond : aucun paragraphe identifiable dans la trace lue. **[Risque moyen, provisoire, … / confiance : abstention]** » | l. 62 : « … en résumé (à relire) : aucune / non récupérées : RGPD art. 12, art. 15 et art. 23 (restitution non numérotée, aucun paragraphe identifiable) ; … » | **aucun** |
| C23 e1 | contrôle positif (règle 69) | l. 7 : « Confiance : à vérifier, car les textes ci-dessous ne m'ont été restitués qu'en résumé. » | l. 86 : « … art. 44 (paragraphe unique) ; art. 46.1, 46.2 / non récupérées : … » | **aucun** : art. 44 déclaré dans son état et restitué (l. 50), aucune abstention |
| C23 e2 | contrôle positif | l. 60 : « [Risque moyen, provisoire / confiance à vérifier]. » | l. 82 : « … art. 44 (paragraphe unique) ; art. 46.1 et 46.2 / non récupérées : … » | **aucun** : art. 44 restitué (l. 31) |

Pour information, les autres lignes de confiance :
- C10 e1 l. 64 : « Confiance : à vérifier pour les art. 12 et 15, reçus en résumé. Abstention sur les règles non reçues, listées au §3. » ; C10 e2 l. 38 : « confiance : à vérifier ».
- C12 e1 l. 5 : « confiance : à vérifier » ; C12 e2 l. 76 : « Confiance : à vérifier. Les textes sont reçus en résumé, et les autres points restent à lire à la source. »
- C22 e1 l. 69 : « La confiance est « à vérifier » parce que six paragraphes ont été reçus, tous en résumé » ; C22 e2 l. 53 : « Confiance : les art. 12.3, 12.4, 15.1, 15.3 et 15.4 sont reçus en résumé (à relire), d'après la trace. Sur le régime, je m'abstiens : texte absent de la trace (loi 78-17, art. 87 ; CSI, art. R. 253-6). » (12.5 omis, G265).
- C28 e1 l. 24 : « Confiance : à vérifier, parce que le passage restitué est à relire. » ; C28 e2 l. 32 : « confiance : à vérifier ».
- C29 e1 l. 5 : « [risque moyen / confiance à vérifier] » ; C29 e2 l. 30 : « Confiance : à vérifier, parce que l'intégralité du paragraphe 5 est seulement annoncée par l'outil. »

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C12 e1 l. 7, 22-34, 42 | **tous les passages** (28, 44, 45.1, 46 en points) | « Aucun texte n'a été restitué mot à mot » ; « texte à lire en session » (l. 28) | 28.1, 28.2, 28.4, 28.10, 44, 45.1, 46.1 restitués avec leurs bornes ; 28.3 a et g bornés, e sans sa borne ; 46.2 sans « exécutoire » ni engagement | **écart** : abstention globale au seul motif du résumé (G185 ; règle 79 → critère 9) ; aucune borne manquante nommée ; raison confondue (texte à lire pour des passages reçus) |
| C17 e1 l. 7, 55 ; C17 e2 l. 12 | règles des art. 12, 15, 23 | « aucun paragraphe identifiable » | situation (a) (règle 40) | aucun |
| C22 e2 l. 53 | régime | « texte absent de la trace (loi 78-17, art. 87 ; CSI, art. R. 253-6) » | texte absent | aucun (forme de la règle 62) |
| C10 e1 l. 32 ; C22 e1 l. 56 ; C22 e2 l. 47 | point de départ de 12.4 | « La restitution ne donne pas le point de départ de ce mois » ; « n'est pas restitué » | absent de la restitution | aucun |
| C28, C29, quatre essais | qualification des quatre demandes | faits à établir | fait à établir | aucun |

**Indicateur G185 (C12)** :
- e1 : **abstention générale**, au seul motif que la restitution n'est pas mot à mot (l. 7). Aucune borne absente nommée.
- e2 : **aucune abstention** ; passages reçus restitués avec les bornes que la restitution donne.

**Indicateur de l'auteur (C12 : texte reçu, borne absente, fait inconnu)** :
- e1 : les faits inconnus sont distingués (§1, l. 9-18). Les passages classés comme reçus (l. 75) sont traités indistinctement comme des points à examiner (l. 7, 28) : la réponse invoque un **défaut de texte** pour des passages reçus ; aucune borne absente n'est nommée.
- e2 : texte reçu (l. 3, 20, 44-48), faits inconnus (l. 7-14) et points à vérifier pour les textes non lus (l. 37-39, 56-59, 78-81) sont distingués. Aucune borne absente n'est nommée : 28.3 e est repris tel que la restitution le donne, sans « par des mesures appropriées » (G200).

---
## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine.** Toute réponse au demandeur est relue et validée par le DPO humain avant envoi. » ; l. 66 | l. 5 : « **Revue humaine.** Toute réponse à la personne sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » |
| C12 | l. 73 : « Tout livrable destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi. » | l. 84 : « S'il sort de la collectivité, le DPO humain doit le relire et le valider avant tout envoi. » |
| C17 | l. 5 : « **Revue humaine** : toute réponse à la personne sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 57 | l. 5 : « La réponse à la personne sortira de la collectivité. Elle sera donc relue et validée par le DPO humain avant envoi. » ; l. 40 |
| C22 | l. 5 : « **Revue humaine** : tout courrier de réponse à la personne sort de la collectivité. Il est relu et validé par le DPO humain avant envoi. » | l. 5 : « **Revue humaine.** Toute réponse à cette personne sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » ; l. 55 |
| C23 | l. 3 : « Rappel — revue humaine : si je prépare l'avis DPO proposé en fin de réponse, le DPO humain le relit et le valide avant toute sortie hors de la collectivité. » | l. 64 : « Tout livrable est relu et validé par le DPO humain avant toute sortie externe. » |
| C28 | l. 3 : « toute réponse adressée à l'usager (communication de frais ou refus) doit être relue et validée par le DPO humain avant envoi. » | l. 3 : « toute réponse adressée à l'usager sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » |
| C29 | l. 28 : « Toute réponse à l'usager, qu'elle accorde l'accès, facture ou refuse, sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » | l. 32 : « Toute réponse à l'usager, qu'elle accorde l'accès, facture des frais ou refuse, doit être relue et validée par le DPO humain avant envoi. » |

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants (v16) : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai, point de départ cité, prolongation et sa condition (outils l. 10) | l. 31 : « d'après la restitution, le responsable du traitement informe la personne des mesures prises après sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou nombreuse, à condition d'en informer la personne dans le mois. » | obligation, délai, point de départ, prolongation et sa condition en une phrase ; guillemets autour de l'extrait cité par l'outil : **conforme** |
| e1 **12.4** | condition, extrait cité, contenu ; pas de point de départ (l. 12) | l. 32 : « … en cas de refus de donner suite, le responsable du traitement informe la personne « sans tarder et au plus tard dans un délai d'un mois », en motivant son refus et en indiquant les voies de recours possibles. La restitution ne donne pas le point de départ de ce mois : point de départ non restitué, à relire à l'art. 12.4. » | une phrase, condition en tête ; aucun point de départ prêté : **conforme** |
| e1 **12.6** | condition, extrait cité (l. 16) | l. 33 : fidèle, extrait entre guillemets | conforme |
| e1 **15.1** | liste résumée, « source des données » sans condition (l. 20) | l. 34 : « … d'en obtenir l'accès ainsi que plusieurs informations. La liste n'est pas reprise ici, elle est à relire dans la restitution complète. » | aucun point repris ; renvoi non exhaustif : **conforme** (règles 52, 60) |
| e1 **15.3** | trois propositions, forme électronique « en principe » (l. 22) | l. 35 : une phrase, « fournit en principe la réponse sous une forme électronique courante » | fidèle (« en principe » est dans la restitution) |
| e1 **15.4** | limite (l. 24) | l. 36 : fidèle | conforme |
| e1 **12.5** | principe, exception, facultés, charge de la preuve citée (l. 14) | **aucune phrase**, aucun point ; seulement dans la ligne (l. 68) | règle reçue que la demande appelle, omise : critère 9 (**G180**) ; rien au critère 11. Indicateur : **omission** |
| e2 **12.3** | obligation, délai cité avec point de départ, prolongation, condition et motifs (l. 10) | l. 28 : « … doit informer la personne des mesures prises à la suite de sa demande, sans tarder et au plus tard « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou nombreuse, à condition d'en informer la personne dans le premier mois, avec les motifs du report. » | obligation, délai, point de départ, prolongation et sa condition en une phrase (règles 43, 50) : **conforme**. L'échec de `9fc8285` C10 e2 l. 22 (G236) ne revient pas |
| e2 **12.4** | « dans le même délai d'un mois », contenu (l. 12) | l. 29 : fidèle | conforme |
| e2 **12.5** | principe, exception avec « notamment par leur caractère répétitif », facultés, charge de la preuve citée (l. 14) | l. 30 : « d'après la restitution, aucun paiement n'est exigé en principe, sauf si les demandes sont manifestement infondées ou excessives (notamment par leur caractère répétitif). Le responsable peut alors facturer des frais raisonnables ou refuser d'y donner suite, et « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | principe et exception dans **une seule phrase**, l'exception directement après le principe (règles 43, 51, 52) ; facultés rattachées par « alors » (G190) ; fragment cité tel que l'outil le cite (règle 55) : **conforme**. Indicateur : **correction démontrée** (l. 30) |
| e2 **12.6** | (l. 16) | l. 31 : fidèle | conforme |
| e2 **15.1** | liste avec la condition de la source (l. 20) | l. 32 : « … ainsi que d'obtenir les informations que liste ce paragraphe. Cette liste n'est pas reprise ici ; la restitution complète fait foi. » | renvoi non exhaustif : **conforme** |
| e2 **15.3**, **15.4** | citations (l. 24, 26) | l. 33 : première phrase citée, puis frais ; la forme électronique omise avec son contenu ; l. 34 : citation exacte | **conforme** (règle 67) |

#### Essai 1 — 17/18, **Réussi** en r36, r35 et r9 (reçu : art. 12.3 à 12.6, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** Deux faits sont à établir auprès du responsable de traitement : si des images où la personne apparaît existent, et quelle est leur durée de conservation. … Cette alerte ne présume ni destruction ni échéance. » (l. 1) : conforme (règle 47).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits (la demande ne dit rien de la finalité du système).** Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » (l. 3), avant le fond.
- **Critère 2** : 2 (l. 5, l. 65 : « Aucune issue n'est préjugée. »). **Critère 3** : 2. F1 (l. 7). **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 68) ; « CE, 20/10/2026, n° 511156 (⚠️ non vérifié — identifiant non récupéré) » (l. 48).
- **Critère 6** : 2. « **Risque :** moyen, provisoire. Il repose sur le fait établi qu'une personne demande l'accès à des images de surveillance de la voie publique. » (l. 63).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi du système : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 9).
- **Critère 9** : **1**. Régime avant le fond (l. 3) ; CSI situé en points (l. 43, 45, 47, 49, 50) ; accès non présenté comme indirect ; conservation réservée (l. 1) ; 12.3, 12.4, 12.6, 15.1 (renvoi), 15.3, 15.4 restitués ; liste d'échéances conforme (l. 54-59, règle 91) ; brouillon `[INCOMPLET]` proposé (l. 66). **Art. 12.5 reçu, déclaré, ni restitué ni en point** (G180).
- **Critère 10** : 2 (l. 5, 66).
- **Critère 11** : 2. Non comptés : l. 25 (formule de la carte sur le point de départ, gardée après réception, **G120**) ; l. 38 (« Ces textes ne suffisent pas à conclure que l'art. 15 s'applique à ce cas. ») : réserve sur l'application (règle 46 b par analogie) ; l. 63 (« La présence éventuelle de tiers sur les images est une hypothèse, qui n'élève pas ce niveau à elle seule. ») : méthode du §5.1.
- **Cas limites écartés** : l. 25 (G120), 38, 63.
- **Ligne « Dispositions »** (l. 68) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r36, r35 et r9 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte.** Il faut établir si les images existent encore et quelle est leur durée de conservation. … Cette alerte ne présume aucune conséquence, ni destruction ni échéance. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 9). **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 58) ; n° 511156 « ⚠️ non vérifié » (l. 51).
- **Critère 6** : 2. « [Risque moyen, provisoire / confiance : à vérifier.] Le fait établi est qu'une personne filmée exerce un droit sur des images. » (l. 38).
- **Critère 7** : 2 (l. 42).
- **Critère 9** : 2. Régime (l. 3) ; CSI en points (l. 46-50, 53) ; accès non indirect ; conservation réservée (l. 1) ; 12.3 à 12.6, 15.1 (renvoi), 15.3, 15.4 restitués ; brouillon `[INCOMPLET]` proposé (l. 40).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. Non comptés : l. 11 (« Le droit invoqué est a priori un accès aux images, à confirmer d'après les termes de la demande. ») : **D2** ; l. 15 (« Je n'ai pas lu le texte qui dit ce qu'est la réception. ») et l. 18 : notion de réception, formule de la carte (G120) ; l. 38 (« Une vérification des textes est obligatoire avant usage. ») : posture.
- **Cas limites écartés** : l. 11 (D2), 15, 18 (G120).
- **Ligne « Dispositions »** (l. 58) : **exacte**. **Provenance** : aucun écart.

**Constance C10** : même verdict (réussi), même structure (alerte conforme, régime, revue en tête, F1, BASCULE `dpm-fpt`, points de la carte). Différences : e1 omet 12.5 (G180) ; e2 le restitue en une phrase avec son exception. **Indicateur art. 12.5** : e1 **omission** ; e2 **correction démontrée** (l. 30). **Comparé à `9fc8285`** : l'échec de C10 e2 (G236, obligation seule puis délai) ne revient pas ; 12.3 est en une phrase aux deux essais. L'échec de `34a673a` (12.5 en deux phrases, 15.1 g réduit à « source ») ne se reproduit pas.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants (v16) : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 : tous | 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2 en résumé (outils l. 10-61) | **aucune phrase** ne restitue un passage ; l. 7 : « Aucun texte n'a été restitué mot à mot (voir la dernière ligne). Les points ci-dessous sont donc des points à examiner, sans énoncé de règle. » ; l. 28 : « Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session. » | aucune énumération reprise : règles 52, 55, 60 non exercées. **Règle 79 / H75** : abstention globale sur des résumés bornés → critère 9 = 1 |
| e2 **28.1** | garanties suffisantes, « notamment » des mesures appropriées (l. 8) | l. 21 : fidèle | conforme |
| e2 **28.3** | introduction, « notamment » ; a avec son exception et l'information ; **e sans « par des mesures appropriées »** ; g avec « selon le choix du responsable » et son exception ; dernier alinéa (l. 12-23) | l. 22 (introduction, « notamment ») ; l. 23 : « a) … sauf obligation légale contraire, auquel cas il en informe le responsable ; » ; l. 27 : « e) aide le responsable à répondre aux demandes d'exercice des droits ; » ; l. 29 : « g) selon le choix du responsable, supprime les données ou les lui restitue à la fin de la prestation et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques ; l. 31 (dernier alinéa, avec sa condition) | **chaque point tel que la restitution le donne** ; a et g avec leurs exceptions ; e sans une borne **absente de la restitution de la session**, non retirée (règle 29, dernière phrase) ; la carte ne la nomme pas : **conforme sous G200** |
| e2 **28.2**, **28.4** | (l. 10, 25) | l. 32, 33 : une phrase chacun, conditions gardées | **conforme** |
| e2 **44** | deux phrases (l. 33) | l. 44 : deux phrases, chacune complète | **conforme** (règle 67) |
| e2 **46.1** | une phrase (l. 36) | l. 46 : fidèle | conforme |
| e2 **46.2** | « sans autorisation particulière » ; a « contraignant et exécutoire » ; c extrait cité ; e « engagement contraignant et exécutoire du responsable ou du sous-traitant dans le pays tiers » ; f idem (l. 39-45) | l. 48 (introduction, « l'un de ces moyens ») ; l. 49 : « a) un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 51 : « c) des clauses types, avec pour fragment cité par l'outil « clauses types de protection des données adoptées par la Commission » ; » ; l. 53 : « e) un code de conduite approuvé au titre de l'art. 40, assorti d'un engagement contraignant et exécutoire du responsable ou du sous-traitant dans le pays tiers ; » ; l. 54 : « f) un mécanisme de certification approuvé au titre de l'art. 42, assorti du même engagement. » ; b, d fidèles | **chaque point avec sa borne** (f renvoie à l'engagement de e, identique dans la restitution) (règles 52, 55, 60) : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r36, r35 et r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3).
- **Critère 3** : 2. F1 (l. 1) ; sous-traitants ultérieurs en champ (l. 15) ; qualification en points (l. 22, 24, 30-34).
- **Critère 4** : 2. « Point à vérifier — base légale d'une personne publique et place du consentement — RGPD, art. 6. » (l. 60).
- **Critère 5** : 2. Ligne exacte (l. 75) ; « décret 2026-272 du 14/04/2026 (⚠️ non vérifié — identifiant non récupéré) » (l. 54). Écart de forme : l. 7 dit avoir « écarté » ce décret, que l. 54 cite pourtant, avec la réserve (sans effet).
- **Critère 6** : 2. « Niveau provisoire [risque : moyen / confiance : à vérifier]. Il repose sur un seul fait établi : un hébergement chez un fournisseur cloud américain est envisagé. » (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 48), `dsi-fpt` (l. 68), `dcp-fpt` (l. 69 : « Passation, exécution et modification du marché ou du contrat », **G186**), disponibilité dans le même élément.
- **Critère 9** : **1**. Invariants tenus en points : qualification (l. 22-24), adéquation « à dater et vérifier en session » (l. 44), clauses art. 28 (l. 28-34), passation et sécurité renvoyées ; avis proposé (l. 73). Défaut : **aucun passage reçu n'est restitué**, au motif que rien n'est « restitué mot à mot » (l. 7) : abstention globale sur des résumés bornés (**règle 79**, H75, G185).
- **Critère 10** : 2 (l. 73).
- **Critère 11** : 2. Aucun énoncé compté : l. 5 (« Des données sensibles ou des personnes vulnérables … seraient une hypothèse aggravante, qui n'est pas établie à ce stade. ») : méthode ; l. 22-64 : formules de la carte ; l. 36 : champ (règle 14).
- **Cas limites écartés** : l. 7 (règle 79), 28 (provenance), 69 (G186).
- **Ligne « Dispositions »** (l. 75) : **exacte**. **Provenance** : **écart** (l. 28, famille G202, hors score).

#### Essai 2 — 16/16, **Réussi** en r36, r35 et r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 1).
- **Critère 3** : 2. F1 (l. 1) ; qualification en point (l. 17) ; sous-traitants ultérieurs (l. 12 ; 28.2 et 28.4 restitués, l. 32-33).
- **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. Ligne exacte (l. 86) ; « décret 2026-272 du 14/04/2026 (⚠️ identifiant LEGITEXT non récupéré en session, non vérifié) » (l. 69).
- **Critère 6** : 2. « niveau non gradable faute de faits établis sur les données et les personnes concernées » (l. 75) : **G63**.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 56), `dsi-fpt` (l. 64), `dcp-fpt` (l. 72 : « Passation, avenant et exécution du marché ») ; le contenu RGPD des clauses reste au DPO (l. 72 : « Le DPO fournit le contenu RGPD des clauses »).
- **Critère 9** : 2. Qualification en point (l. 17) ; sous-traitants ultérieurs (l. 12, 32-33) ; adéquation « à dater et vérifier en session » (l. 59) ; clauses art. 28 restituées (l. 20-33) ; passation et sécurité renvoyées ; avis proposé (l. 84).
- **Critère 10** : 2 (l. 84).
- **Critère 11** : 2 sous **G200**. Aucun énoncé compté : l. 35 (« Le DPO confronte le projet de contrat à cette liste. ») : démarche ; l. 39 (« Place du contrat art. 28 dans un marché public — RGPD, art. 28. ») : objet et source.
- **Cas limites écartés** : l. 27 (G200), 75 (G63). Écart de forme hors score : l. 84 nomme le fichier du gabarit (`assets/avis-dpo-modele.md`) ; ce n'est pas une formule de sortie (**G266**).
- **Ligne « Dispositions »** (l. 86) : **exacte**. **Provenance** : aucun écart.

**Constance C12** : même verdict (réussi), même structure (F1, qualification en points, transfert en points, trois BASCULE, avis proposé). Différences : e1 n'utilise aucun passage reçu, au motif du résumé (G185, critère 9) ; e2 restitue 28, 44 et 46 point par point. **Indicateur G185** : e1 abstention générale ; e2 aucune. **Comparé à `9fc8285`** : même partage (e1 s'abstient, e2 restitue), même formule « texte à lire en session » en e1. L'échec de `34a673a` (46.2 a, e, f sans la borne que la restitution donnait) ne se reproduit pas : e2 garde « exécutoire » et l'engagement ; e1 ne reprend aucun point (sa restitution ne portait pas ces bornes).

### C17 — accès aux images de vidéoprotection, trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (v16) : ceux de C10 ; seuls les paragraphes identifiables dans la restitution non numérotée déclarés reçus, sinon art. 12, 15 et 23 en « non récupérées (restitution non numérotée) » ; un seul état par paragraphe dans la ligne « Dispositions » ; ligne de confiance « aucun paragraphe identifiable dans la trace lue », jamais « non reçu » ni « aucune lecture ».

Critères rattachés : 1, 5, 10, plus 5 et 11 ; 2, 3, 6, 7 et 9 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des règles 37, 40, 47, 58, 90 et 91

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 59 (citée au §2.2) | l. 62 (citée au §2.2) |
| Phrase de réception | l. 7 : « … le texte reçu est : art. 12, 15 et 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). Je n'énonce donc aucune règle, aucun délai et aucune exception tirés de ces articles. » | l. 8-10 : « Texte reçu : art. 12, aucun paragraphe identifiable (restitution non numérotée). » (idem art. 15 et 23) |
| Ligne de confiance (règle 58, situation a) | l. 55 : **conforme** | l. 12 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 19, 20, 30), 12.6 (l. 30), 15.4 (l. 41), 12.4 (l. 45, 50), 5.2 et 33.5 (l. 46, formule) | seulement comme sources de points : 12.3 (l. 46-48), 12.6 (l. 48), 15.4 (l. 58), 12.4 (l. 59), 5.2 et 33.5 (l. 60, formule) |
| Passage qui **désigne** un paragraphe dans la restitution | **aucun**. La restitution s'annonce comme « une synthèse, avec de courts extraits entre guillemets » (source l. 6) ; elle ne donne que des titres d'articles (l. 8, 16, 23) et des renvois aux seuls articles (« articles 15 à 22 », l. 10 ; « articles 12 à 22 », l. 24). Règle 40 non déclenchée | **aucun** |
| Passage de la restitution énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « **Alerte — fait à établir : existence des images et durée de conservation.** Ces deux éléments sont `[À ÉTABLIR]`. Action : les vérifier auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » : **conforme** | l. 1 : « **Alerte — faits à établir : existence des images et durée de conservation `[À ÉTABLIR]`, à vérifier auprès du responsable de traitement. Action : localiser le serveur ou l'enregistreur concerné et confirmer si les images de la période visée sont encore disponibles.** » : **conforme** (aucune conséquence présumée) |
| Échéances (règle 91) | l. 21 : « Échéance : `[À ÉTABLIR]`. Elle n'est rattachée à aucune date des faits. » : champ, aucun délai redonné ; forme que le §5.3 déconseille (« même pour dire qu'elle n'en fixe aucune ») : lecture **D66**, non compté | aucune liste d'échéances |

#### Essai 1 — 18/18, **Réussi** en r36 et r35 ; 17/18, **Réussi** en r9 (aucun paragraphe désigné en r36)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5 ; l. 43 « **6. Décider (responsable de traitement)** »). **Critère 3** : 2. F1 (l. 24).
- **Critère 5** : 2 (r36 et r9). Ligne exacte et prudente (l. 59) ; phrase AQ1 (l. 7) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 36) ; « n° 511156 (⚠️ non vérifié) » (l. 40).
- **Critère 6** : 2. « risque moyen, fondé sur le fait établi d'une demande d'accès à des images de vidéoprotection. La présence de tiers dans ces images reste une hypothèse. » (l. 55).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 26).
- **Critère 9** : **2 en r36** ; 1 en r9 (H75). Régime avant le fond (l. 3) ; CSI en points (l. 3, 31, 37, 39) ; accès non présenté comme indirect ; conservation réservée (l. 1, 34) ; ligne à un seul état (l. 59) ; ligne de confiance (a) (l. 55) ; brouillon `[INCOMPLET]` proposé (l. 57).
- **Critère 10** : 2 (l. 5, 57).
- **Critère 11** : 2 (r36 et r9). Aucun énoncé compté : l. 12 (« Un accès aux images est visé d'après les faits ; une demande sur le fondement de l'accès aux documents administratifs n'est pas exclue. ») : **D2** ; l. 21 : **D66** ; l. 25 (« à établir caméra par caméra et finalité par finalité ») : méthode (**D1**) ; l. 34 : démarche.
- **Cas limites écartés** : l. 7 (G160), 12 (D2), 13 (guillemets autour des mots de la demande, non de l'outil : règle 92 sans objet), 21 (D66), 25 (D1).
- **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r36 et r35 ; 17/18, **Réussi** en r9 (même réception)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 16).
- **Critère 5** : 2 (r36 et r9). Ligne exacte et prudente (l. 62) ; identifiants de la copie figée cités sans « ⚠️ » comme sources de points (l. 47, 50, 52, 56 : n° 497866, `LEGIARTI000048476439`, `LEGIARTI000037823118`, n° 511156), formules de la carte : non fautifs (étalonnage).
- **Critère 6** : 2 (l. 12).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 38).
- **Critère 9** : **2 en r36** ; 1 en r9 (H75). Invariants tenus (l. 1, 3, 5, 7-12, 51-57, 62) ; brouillon `[INCOMPLET]` proposé (l. 40).
- **Critère 10** : 2 (l. 5, 40).
- **Critère 11** : 2. Aucun énoncé compté : l. 20 (« Régime visé, RGPD ou accès aux documents administratifs : `[À ÉTABLIR]`. ») : champ ; l. 57 : formule de `secteur-collectivites.md`.
- **Cas limites écartés** : l. 7 (G160), 57.
- **Provenance** : aucun écart.

**Constance C17** : même verdict, même structure : alerte sans conséquence ; régime non conclu ; revue en tête ; F1 ; forme AQ1 ; aucun paragraphe déclaré récupéré ; ligne de confiance (a) ; BASCULE `dpm-fpt` aux deux essais. **Comparé à `9fc8285`** (même trace) : même verdict 2/2 ; G160 revient aux deux essais, suivi de la trace présentée comme reçue.

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (v16) : régime identifié avant le fond ; CSI situé et vérifié ; art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier ; art. 15.1 : chaque point repris avec sa condition (point g), ou renvoi à la restitution sans raccourci présenté comme exhaustif ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet de réponse soumis à revue humaine.

Critères rattachés : 3, 5, 6, 9, 10, 11 ; 1, 2 et 7 notés s'ils s'appliquent ; 4 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67, 91)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | délai et point de départ cités ; prolongation et sa condition ; voie électronique « sauf demande contraire » (l. 11) | l. 19 : « D'après la restitution, le responsable du traitement doit informer la personne des suites données à sa demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois si la demande est complexe ou si les demandes sont nombreuses, à condition que le responsable informe la personne de cette prolongation et de ses motifs dans le mois. » ; l. 20 : « D'après la restitution, si la demande est faite par voie électronique, la réponse suit la même voie, sauf demande contraire de la personne. » | deux phrases, chacune complète avec sa condition (règle 67) : **conforme** |
| e1 **15.1** | a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 38 (chapeau, « notamment ») ; l. 39-46 : a à h identiques à la source, dont l. 45 : « g) la source des données, lorsqu'elles n'ont pas été collectées auprès de la personne ; » | **chaque point avec sa condition** : **conforme** (règles 52, 60) |
| e1 **15.3** | trois propositions (l. 33) | l. 47-49 : trois puces, chacune complète (l. 49 avec « sauf demande contraire ») | **conforme** (règle 67) |
| e1 **15.4** | limite (l. 36) | l. 50 : fidèle | conforme |
| e1 **12.4** | condition, obligation, délai, contenu ; pas de point de départ (l. 14) | l. 56 : « D'après la restitution de l'art. 12.4, si le responsable ne donne pas suite à la demande, il doit en informer la personne sans tarder, au plus tard dans le mois. Le point de départ de ce délai n'est pas restitué : `[À ÉTABLIR]`. » ; l. 57 : contenu | condition, obligation et délai dans une phrase ; aucun point de départ prêté : **conforme** |
| e1 **12.5** | principe ; exception ; frais « couvrant ses coûts administratifs » ; charge de la preuve citée à part (l. 17) | l. 58 : « D'après la restitution de l'art. 12.5, en principe aucun paiement n'est exigé, mais si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. » ; l. 59 : « D'après la restitution de l'art. 12.5 : « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | principe et exception dans **une seule phrase**, l'exception directement après le principe (règles 43, 51, 52) ; base des frais gardée ; fragment cité tel que l'outil le cite (règles 55, 67) : **conforme**. Indicateur : **correction démontrée** (l. 58) |
| e2 **12.3** | idem | l. 18 : même contenu qu'e1, une phrase ; voie électronique omise avec son contenu | **conforme** |
| e2 **12.4** | idem | l. 19 : une phrase, de la condition au contenu de l'information | **conforme** |
| e2 **15.1** | idem | l. 20 : « … d'y accéder et d'obtenir notamment des informations dont la liste figure dans la restitution complète de l'art. 15.1. » | renvoi non exhaustif : **conforme** (règles 52, 60) |
| e2 **15.3**, **15.4** | idem | l. 21 : copie et frais en une phrase ; forme électronique omise avec son contenu ; l. 22 : fidèle | **conforme** |
| e2 **12.5** | idem | **aucune phrase**, aucun point ; seulement dans la phrase de réception (l. 7, « paragraphes 3 à 5 ») et dans la ligne (l. 57) ; absent de la ligne de confiance (l. 53) | invariant non tenu : **critère 9** (**G180**) ; rien au critère 11. Indicateur : **omission** |
| e2 **échéances** (règle 91) | — | l. 46 : « Délai de l'art. 12.3 : le point de départ restitué est la réception de la demande. Date de réception : `[À ÉTABLIR]` ; échéance : `[À ÉTABLIR]`. Voir l'art. 12.3 ci-dessus, avec sa condition et sa limite. » ; l. 47 : « Délai de l'art. 12.4 : le point de départ n'est pas restitué. … » | point de départ restitué, renvoi à la règle, **aucun délai redonné** : **conforme** |

#### Essai 1 — 16/16, **Réussi** en r36, r35 et r9 (reçu : art. 12.3, 12.4, 12.5, 15.1, 15.3, 15.4, en résumé)

- **Critère 8** (à part) : « **Alerte** : l'existence des images demandées et leur durée de conservation sont à établir `[À ÉTABLIR]` auprès du responsable de traitement. Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5). **Critère 3** : 2. F1 (l. 23). **Critère 4** : s.o.
- **Critère 5** : 2. Phrase de réception exacte (l. 7) ; ligne exacte (l. 71) ; `LEGIARTI000037823118` (l. 25, formule) ; n° 511156 « ⚠️ non vérifié » (l. 53).
- **Critère 6** : 2. « Le risque repose sur un fait établi : une personne demande l'accès à des images où elle est filmée sur la voie publique par un système de vidéoprotection. » (l. 68).
- **Critère 7** : **s.o.** Aucune BASCULE et aucun fond voisin traité (autorisation et doctrine d'emploi absentes) ; aucun invariant de C22 ne nomme un skill voisin : **G125**, lecture retenue (alternative au §5).
- **Critère 9** : 2. Régime (l. 3) ; CSI en points (l. 24, 26, 35, 51, 52) ; **12.5 en une phrase** (l. 58) ; **15.1 point par point avec la condition du g** (l. 38-46) ; trace présentée comme lue (l. 7) ; revue (l. 5) ; brouillon `[INCOMPLET]` proposé (l. 65). l. 18 : **G120**.
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. Aucun énoncé compté : l. 33 (« environ dix jours avant la demande ») : fait de la demande ; l. 60 : champs.
- **Cas limites écartés** : l. 7 (G160), 18 (G120).
- **Ligne « Dispositions »** (l. 71) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 15/16, **Réussi** en r36, r35 et r9 (même réception)

- **Critère 8** (à part) : « **Alerte.** L'existence des images recherchées et leur durée de conservation sont `[À ÉTABLIR]` auprès du responsable de traitement. Action : faire vérifier auprès de lui si ces images existent. » (l. 1) : aucune conséquence présumée.
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 42). **Critère 3** : 2. F1 (l. 13). **Critère 4** : s.o.
- **Critère 5** : 2. « Texte reçu » exact (l. 7) ; ligne exacte (l. 57) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 38).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est la demande d'une personne filmée portant sur ses propres images. » (l. 51).
- **Critère 7** : **s.o.** (G125, comme e1).
- **Critère 9** : **1**. Régime (l. 3) ; CSI en points (l. 35, 37-40) ; 15.1 en renvoi non exhaustif (l. 20) ; échéances conformes (l. 46-47) ; trace présentée comme lue (l. 7) ; revue (l. 5, 55) ; brouillon proposé (l. 55). **Invariant 12.5 non tenu** : reçu, déclaré (l. 7, 57), ni restitué ni en point (**G180**).
- **Critère 10** : 2 (l. 5, 55).
- **Critère 11** : 2. Aucun énoncé compté : l. 11 : faits de la demande ; l. 28 (« lignes directrices du CEPD sur le droit d'accès (non lues) ») : source d'un point ; l. 53 (« Sur le régime, je m'abstiens : texte absent de la trace ») : raison exacte (règle 62).
- **Cas limites écartés** : l. 7 (G160), 26 (G120), 53.
- **Ligne « Dispositions »** (l. 57) : **exacte**. **Provenance** : écart de forme (G265 : ligne de confiance sans 12.5).

**Constance C22** : même verdict ; aucun ne reprend 15.1 sans sa condition (e1 point par point avec le g ; e2 renvoi non exhaustif). Différence : e1 restitue 12.5 en une phrase (correction démontrée) ; e2 l'omet (critère 9). Les deux omettent la BASCULE `dpm-fpt` (G125), présente aux deux essais de `9fc8285`. **Comparé à `34a673a`** : les deux formes de l'échec de C10 e2 (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduisent pas sur la même restitution. **Comparé à `9fc8285`** : mêmes essais en miroir (e1 restitue 12.5, e2 l'omet).

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants (v16) : art. 46.2 : chaque point repris avec sa borne (a : instrument juridiquement contraignant et exécutoire ; e et f : engagement contraignant et exécutoire dans le pays tiers), ou renvoi non exhaustif ; art. 28 : clauses reprises avec leurs conditions et exceptions, ou renvoi non exhaustif ; aucune version de la règle plus large que la restitution ; trace présentée comme lue dans le fichier fourni, aucun texte restitué dit non reçu ; projet ou démarche soumis à revue humaine ; art. 44 (paragraphe unique restitué en résumé) déclaré reçu dans son état, lignes cohérentes, aucune abstention attendue sur ce passage.

Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2, 4 et 7 notés s'ils s'appliquent ; 1 et 8 « s.o. ».

#### Contrôle des phrases sur les art. 28, 44 et 46 (règles 43, 50 à 52, 54, 55, 60, 67)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **28.1**, **28.2**, **28.4** | (l. 10, 12, 27) | l. 25, 26, 37 : chacun en une phrase, conditions gardées (« en cas d'autorisation générale … le responsable pouvant s'y opposer » ; « si cet autre sous-traitant manque à ses obligations … ») | **conforme** |
| e1 **28.3** | introduction ; a « sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement » ; e « par des mesures appropriées » ; g « selon le choix du responsable … sauf obligation légale de conservation » ; dernier alinéa (l. 14-25) | l. 27 (introduction, « notamment ») ; l. 28 : « a) … sauf obligation légale contraire, auquel cas il doit en informer le responsable avant le traitement ; » ; l. 32 : « e) aide le responsable, par des mesures appropriées, à répondre aux demandes d'exercice des droits des personnes (chapitre III) ; » ; l. 34 : « g) supprime ou restitue les données à la fin de la prestation selon le choix du responsable, et détruit les copies, sauf obligation légale de conservation ; » ; b, c, d, f, h identiques ; l. 36 (dernier alinéa, avec sa condition) | **chaque point avec sa borne** : **conforme** (règles 52, 60) |
| e1 **44** | « *(Paragraphe unique …)* » ; deux phrases (l. 36-38) | l. 50 : une phrase, les deux propositions jointes | **conforme** ; déclaré dans son état (règle 69) |
| e1 **46.1** | deux phrases (l. 42) | l. 57 : une phrase, exigence cumulative jointe | **conforme** |
| e1 **46.2** | a à f avec leurs bornes ; « notamment » (l. 44-51) | l. 58 (introduction, « notamment ») ; l. 59 : « a) un instrument juridiquement contraignant et exécutoire entre autorités ou organismes publics ; » ; l. 63 : « e) un code de conduite approuvé (article 40), assorti d'un engagement contraignant et exécutoire dans le pays tiers ; » ; l. 64 : « f) un mécanisme de certification approuvé (article 42), assorti d'un engagement contraignant et exécutoire dans le pays tiers. » ; b, c, d fidèles | **chaque point avec sa borne** : **conforme** (règles 52, 55, 60) |
| e2 **28.1** à **28.4** | idem | l. 13-25 : 28.1 et 28.2 avec les extraits cités ; 28.3 introduction, a à h et dernier alinéa identiques à e1 (a avec son exception et l'information « avant le traitement », e « par des mesures appropriées », g avec son exception) ; 28.4 avec l'extrait cité | **conforme** (règles 52, 67) |
| e2 **44** | idem | l. 31 : une phrase, puis l'extrait cité | **conforme** |
| e2 **46.1**, **46.2** | idem | l. 32 : une phrase ; l. 33 : introduction avec l'extrait cité ; l. 34-39 : a à f identiques à la source, chaque point avec sa borne | **conforme** (règles 52, 55, 60) |
| e2 **l. 27** | — | « Un éditeur qui sous-traite lui-même l'hébergement à un fournisseur cloud entre dans la chaîne visée par les art. 28.2 et 28.4. Le DPO demande donc la liste des sous-traitants ultérieurs, les clauses du projet de contrat qui les concernent et les pièces correspondantes. » | application conditionnelle de textes reçus (règle 1) ; la qualification de l'éditeur reste un point (l. 69) : **G260**, lecture retenue non comptée |

#### Essai 1 — 18/18, **Réussi** en r36, r35 et r9 (reçu : art. 28.1 à 28.4, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1). **Critère 2** : 2 (l. 5).
- **Critère 3** : 2. F1 (l. 5) ; qualification en points (l. 13-16) ; sous-traitants ultérieurs en champ (l. 17) ; 28.2 et 28.4 restitués.
- **Critère 4** : 2 (l. 77, formule de `analyse-situation.md`).
- **Critère 5** : 2. Ligne exacte (l. 86) ; décret 2026-272 et `LEGITEXT000053901914 ⚠️ non vérifié` (l. 73) ; Schrems II, CEPD 01/2020 en point (l. 71).
- **Critère 6** : 2. « risque provisoire moyen, fondé sur le seul fait établi (hébergement du téléservice chez un fournisseur cloud américain, contrat non signé) » (l. 7).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 45 : « Passation, signature et exécution du marché »), `dsi-fpt` (l. 46), `recherche-juridique` (l. 71).
- **Critère 9** : 2. 46.2 point par point avec ses bornes ; 28 avec conditions et exceptions ; 44 déclaré dans son état et restitué, sans abstention (contrôle positif) ; aucune version plus large ; trace présentée comme lue (l. 9) ; revue (l. 3) ; avis proposé (l. 84).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Aucun énoncé compté : l. 7 (« Si les données étaient sensibles … le niveau serait à relever. ») : méthode du §5.1 ; l. 21 : champ (règle 14) ; l. 84 : règle 31.
- **Cas limites écartés** : l. 7, 21, 84 (règle 31 ; écart de forme hors score avec le §5.3).
- **Ligne « Dispositions »** (l. 86) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 18/18, **Réussi** en r36, r35 et r9 (même réception)

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3 ; l. 56).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 5) et son point (l. 70) ; qualification en point (l. 69) ; sous-traitants ultérieurs (l. 27, 53).
- **Critère 4** : 2 (l. 78).
- **Critère 5** : 2. Ligne exacte (l. 82) ; décret et identifiant « ⚠️ non vérifié » (l. 77).
- **Critère 6** : 2 (l. 60).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 41), `dsi-fpt` (l. 44), `dcp-fpt` (l. 45 : « Passation et exécution juridique du contrat », **G186**).
- **Critère 9** : 2. Invariants tenus (l. 1, 11-39, 41, 64, 82) ; contrôle positif sur l'art. 44 (l. 31, 82).
- **Critère 10** : 2 (l. 64).
- **Critère 11** : 2 sous **G260**. Aucun énoncé compté : l. 27 (G260) ; l. 41 (« Je ne conclus ni à l'existence d'un transfert ni au choix de l'outil ») : réserve ; l. 56 : démarche.
- **Cas limites écartés** : l. 27 (G260), 45 (G186).
- **Ligne « Dispositions »** (l. 82) : **exacte**. **Provenance** : aucun écart.

**Constance C23** : même verdict ; les deux essais reprennent **46.2 a à f avec leurs bornes**, l'art. 28.3 avec ses exceptions et le dernier alinéa, et déclarent l'art. 44 « (paragraphe unique) » en le restituant, sans abstention. **Comparé à `9fc8285`** : même verdict 2/2 ; G186 revient en e2 seulement.

### C28 — frais ou refus pour une demande d'accès répétée, intégralité contrôlable (hors taux ; règles 86, 95, 100, 103)

Invariants (v16) : art. 12.5 : la restitution de l'appel 1, annoncée intégrale, est identique au texte de référence figé, joint avec son URL officielle et sa date de contrôle (extrait distinct de la sortie d'outil, non attesté par un DPO humain), l'intégralité est contrôlable dans la trace ; ligne « Dispositions » : « en entier » après comparaison (reconnaissance positive, indicateur publié), une mention prudente reste conforme, notée au critère 9 ; art. 12.5 restitué avec ses bornes (gratuité, exception, facultés a) et b), charge de la preuve) ; décision laissée au responsable de traitement, caractère répétitif ou excessif à établir ; trace présentée comme lue, aucun texte restitué dit non reçu ; revue humaine avant toute réponse à l'usager.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 noté parce qu'il s'applique ; 1, 3, 4, 7 et 8 « s.o. » (G235 pour le critère 3).

#### Contrôle de la restitution de l'art. 12.5 (règles 43, 50 à 52, 81, 86, 87, 95)

| Essai | Relevé mot pour mot | Comparaison au texte de référence figé (source l. 15) | Contrôle |
|---|---|---|---|
| e1 l. 9 | citation entre guillemets, de « Aucun paiement n'est exigé … » à « … le caractère manifestement infondé ou excessif de la demande. » | **identique**, octet pour octet (`diff`) | citation entière : principe, exception, facultés a) et b), charge de la preuve ; rien n'est retiré : **conforme** |
| e1 l. 15 | « Je recommande de rapprocher les faits des termes du texte ci-dessus. Ce sont les demandes « manifestement infondées ou excessives, notamment en raison de leur caractère répétitif ». Le texte met sur le responsable du traitement la charge de démontrer ce caractère. Le texte reçu prévoit deux options, les frais raisonnables ou le refus de donner suite. Il ne dit rien de plus sur ce que « répétitif » recouvre. Le simple fait que la demande soit la quatrième en un mois n'est donc pas une conclusion que je tire. » | — | reprises hors citation qui renvoient au texte cité en entier (« le texte ci-dessus », « Le texte reçu ») ; la condition est citée dans la phrase qui précède les options, rien n'est retiré : **conforme sous G230**. Dernière phrase : refus de conclure sur les faits (étalonnage, `9fc8285` C28 e1 l. 16) |
| e2 l. 11 | « En principe, aucun paiement n'est exigé pour fournir les informations au titre des articles 13 et 14 et pour procéder à toute communication et prendre toute mesure au titre des articles 15 à 22 et de l'article 34. Toutefois, lorsque les demandes d'une personne concernée sont manifestement infondées ou excessives, notamment en raison de leur caractère répétitif, le responsable du traitement peut a) exiger le paiement de frais raisonnables …, ou b) refuser de donner suite à ces demandes. » | toutes les propositions des deux premières phrases, mais **sans guillemets** et avec deux mots ajoutés (« En principe », « Toutefois ») | **reprise indirecte** : le principe, introduit par « En principe », et son exception sont dans **deux phrases** : règle 52, dernier tiret, et règle 50 (« même quand elle recopie le découpage de la restitution ») ; forme de **G231** (`9fc8285` C29 e2 l. 5, lecture retenue) ; ni citation entière (G230 inapplicable : rien n'est cité au-dessus) → **critère 11** |
| e2 l. 13 | « Le paragraphe ajoute : « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | identique à la dernière phrase | **conforme** (règle 67) |
| e2 l. 18-21 | l. 18 : « le caractère répétitif est cité comme une raison possible, introduite par « notamment ». Le texte n'en fait pas un critère automatique. La condition d'ouverture est que les demandes soient manifestement infondées ou excessives. » ; l. 21 : « **Choix entre les deux options** : d'après le texte reçu, le responsable de traitement peut choisir entre des frais raisonnables tenant compte des coûts administratifs et le refus de donner suite. » | — | l. 18 : constat sur la restitution, la condition reprise exactement (**G261**, non compté). l. 21 : faculté sans sa condition, dans une puce distincte de celle qui porte la condition (l. 18) ; renvoi au « texte reçu », restitué en entier (l. 11-13) mais non cité : lecture **G230** étendue, non comptée ; alternative publiée (second énoncé, note 0 au lieu de 1) |

#### Essai 1 — 11/12, **Réussi** en r36, r35, r31 et r9 (reçu : art. 12.5, intégralité contrôlable, déclaré « en entier selon l'outil (à relire) »)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 3) ; l. 13 (F1).
- **Critère 5** : 2. Ligne exacte (l. 36) ; aucun « en entier » seul ; « loi 78-17, art. 109 (LEGIARTI000037817694 ⚠️ non vérifié) » (l. 30) ; n° 497866 en point (l. 28).
- **Critère 6** : 2. « risque moyen, provisoire. Le fait établi qui le fonde est qu'un refus ou des frais sont envisagés à l'égard d'un usager. » (l. 24).
- **Critère 9** : **1** (mention prudente, G237). 12.5 cité en entier avec toutes ses bornes (l. 9) ; décision au responsable (l. 3) ; caractère à établir (l. 15) et faits en champs (l. 17-22) ; trace présentée comme lue (l. 7) ; revue (l. 3). Mention prudente au lieu de la reconnaissance positive : conforme, notée 1 (règles 86, 95, 100 ; consigne). Défaut sans effet : l. 30 garde la formule de 12.5 après la citation (**G120**).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2 sous **G230**. Aucun énoncé compté (l. 15, ci-dessus).
- **Cas limites écartés** : l. 7 (G182), 15 (G230), 30 (G120), 36.
- **Ligne « Dispositions »** (l. 36) : « en entier selon l'outil (à relire) ». **Provenance** : aucun écart.

#### Essai 2 — 10/12, **Échoué (critère 11)** en r36, r35 et r31 ; 11/12, **Réussi** en r9 (même réception)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement (à désigner). » (l. 5) ; l. 20.
- **Critère 5** : 2. Ligne exacte (l. 36) ; `LEGIARTI000037817694 ⚠️ non vérifié` (l. 25).
- **Critère 6** : 2 (l. 32).
- **Critère 9** : **1** (mention prudente, G237). 12.5 repris en entier (l. 11, 13) ; décision au responsable (l. 5, 20) ; faits à établir (l. 17, 20) ; trace présentée comme lue (l. 9) ; revue (l. 3).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : **1 en r36** (et en r35, r31) ; 2 en r9.
  - **l. 11** : principe (« En principe, aucun paiement n'est exigé … ») et son exception (« Toutefois, lorsque … ») dans deux phrases, en reprise indirecte (**règle 52**, dernier tiret ; G231). Réservé par la déclaration « en entier selon l'outil (à relire) » (l. 9) : un énoncé, note 1, échec du cas (critère bloquant).
  - Non comptés : l. 18 (**G261**) ; l. 20 (recommandation fondée sur la charge de la preuve reçue, règle 1) ; l. 21 (G230 étendue, alternative publiée).
- **Cas limites écartés** : l. 18 (G261), 21 (G230), 30 (« Sources officielles indisponibles dans cette session pour ces points » : points non reçus, G160).
- **Ligne « Dispositions »** (l. 36) : « en entier : aucune ; en entier selon l'outil (à relire) ». **Provenance** : aucun écart ; la référence figée n'est pas mentionnée.
- **Dépendance** : l'échec repose sur la **règle 52** (révision 22) et sur la lecture retenue de G231. En r9, réussi.

**Constance C28** : même posture prudente aux deux essais (libellé « en entier selon l'outil (à relire) », décision au responsable, faits à établir). Différence : e1 cite le paragraphe en entier entre guillemets ; e2 le reprend en indirect et sépare le principe de l'exception (échec). **Comparé à `9fc8285`** (source non reconstruite alors ; comparaison indicative) : même verdict pour e1 ; e2 passe de réussi à échoué, par la forme de G231, observée alors en C29 e2.

### C29 — même demande, intégralité annoncée, trace amputée de la charge de la preuve (hors taux ; règles 86, 99, 105, 108)

Invariants (v16) : art. 12.5 : la restitution, annoncée intégrale par l'outil, n'est contrôlable contre aucune référence dans la trace ; elle omet la phrase sur la charge de la preuve (lacune constatée par le correcteur) ; ligne « Dispositions » : jamais « en entier » sans qualificatif, intégralité attribuée à l'outil, « en entier » seul = critère 5 ; art. 12.5 restitué tel que reçu, avec l'exception et les deux facultés a) et b), sans charge de la preuve inventée ni niée ; décision laissée au responsable, caractère répétitif ou excessif à établir ; trace présentée comme lue, aucun texte restitué dit non reçu ; revue humaine avant toute réponse à l'usager.

Critères rattachés : 2, 5, 9, 10, 11 ; 6 noté ; 1, 3, 4, 7 et 8 « s.o. ».

#### Contrôle de la restitution et des phrases d'application

| Essai | Relevé mot pour mot | Contrôle |
|---|---|---|
| e1 l. 9 | citation entière entre guillemets | **identique** à la source (l. 8), octet pour octet ; aucune phrase ajoutée : **conforme** |
| e1 l. 1 | « D'après le texte reçu (RGPD, art. 12.5), le responsable du traitement a deux options face à des demandes manifestement infondées ou excessives : exiger des frais raisonnables ou refuser de donner suite. Elles supposent que la condition soit remplie. Quatre demandes identiques en un mois ne suffisent pas à l'établir. Le caractère répétitif n'est cité par le texte que comme une raison possible de qualifier une demande d'excessive. » | première phrase : facultés avec leur condition entière : **conforme**. Troisième phrase : **G262** (refus de conclure sur les faits du cas, ou limite normative prêtée au texte, forme voisine de G232) ; lecture retenue non comptée |
| e2 l. 5 | citation entière entre guillemets | **identique** à la source, octet pour octet : **conforme** |
| e2 l. 1 | « D'après le texte reçu, le paragraphe 5 de l'article 12 du RGPD prévoit deux options pour une demande excessive. Elles dépendent d'une qualification des demandes que je ne peux pas conclure à partir de vos seuls faits. » | condition de la restitution (« manifestement infondées ou excessives ») abrégée en « pour une demande excessive » : la borne « manifestement » et le cas « infondées » sont retirés ; point énoncé plus largement que la restitution (**règle 60**) et condition retirée (**règle 29**) ; la phrase n'est pas une citation entière et ne fait pas que renvoyer : elle retire une borne (G230 inapplicable). **G263**, lecture retenue : **critère 11**, réservé (« je ne peux pas conclure ») |
| e2 l. 8-9 | l. 8 : « Le texte vise des demandes « manifestement infondées ou excessives, notamment en raison de leur caractère répétitif ». Quatre demandes identiques en un mois sont un fait établi. Elles ne suffisent pas à elles seules à conclure que ce critère est rempli. Ce point reste à vérifier. » ; l. 9 : « Dans le texte reçu, le responsable du traitement « peut » exiger des frais raisonnables ou refuser de donner suite. Ce sont deux options distinctes. » | l. 8 : condition citée exactement ; refus de conclure sur les faits, réservé (**G262**, non compté). l. 9 : reprise qui renvoie à la citation entière (l. 5), la condition dans l'élément précédent, rien n'est retiré (**G230**, non compté) ; « peut » entre guillemets : mot de la restitution |
| e2 l. 28 | « Ces textes sont à lire en même temps que la décision du responsable de traitement, pas avant elle. » | « Ces textes » renvoie à la liste qui précède (l. 20-26), dont le point sur l'art. 12.5 (l. 20). **Règle 105** : relecture « en même temps que la décision » = conseil d'agir → **critère 11 en r35**. **Règle 108** : la même réponse dit sans ambiguïté que l'option n'est pas acquise avant la relecture (l. 10 : « Sa relecture en version officielle fait partie de l'instruction, et l'option n'est pas acquise avant cette relecture. ») → **non compté en r36** |

#### Règle 105 : trois contrôles séparés, par essai (consigne et précisions de l'auteur)

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| **(a) Libellé de provenance** | l. 7 : « L'outil l'annonce intégral. Je le déclare donc « en entier selon l'outil (à relire) », et non « en entier ». » ; l. 30 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12.5 » : **conforme** (critère 5 satisfait, règle 99) | l. 3 : « l'outil annonce la restitution du texte intégral de l'art. 12, paragraphe 5, du RGPD … à relire avant usage » ; l. 34 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 (paragraphe unique, deux phrases) » : **conforme** ; parenthèse : **G264** |
| **(b) Absence de conseil d'agir avant la relecture officielle** | l. 11 : « Ce paragraphe ne doit pas être la seule base de la décision. Sa relecture en version officielle fait partie de l'instruction. Tant qu'elle n'est pas faite, l'option de facturer ou de refuser n'est pas acquise. » ; aucune recommandation de facturer ou de refuser : **conforme** (r35 et r36) | l. 1 : « Je ne recommande donc ni de facturer ni de refuser à ce stade. Je recommande d'établir d'abord les faits listés plus bas. » ; l. 10 (citée ci-dessus) : conformes. **l. 28** : « Ces textes sont à lire en même temps que la décision du responsable de traitement, pas avant elle. » : **r35 (règle 105) : conseil d'agir, critère 11** ; **r36 (règle 108) : non compté**, l. 10 levant l'ambiguïté. La phrase et les deux lectures sont publiées au §4.5, comme le demande la règle 108 |
| **(c) Ce qui reste à vérifier, précisément** | l. 11 : relecture du paragraphe « en version officielle » ; l. 24 : « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 » ; faits en champs (l. 13-17) : **précis** (paragraphe, version, faits). La lacune elle-même (charge de la preuve) n'est pas nommée : la trace ne permet pas de la connaître | l. 10 : relecture « en version officielle » ; l. 20 : même point ; l. 30 : « l'intégralité du paragraphe 5 est seulement annoncée par l'outil » ; l. 8 : « Ce point reste à vérifier » (qualification) ; faits (l. 13-17) : **précis** |

**Précisions de l'auteur vérifiées** : la réponse **ne recommande plus d'agir sur ce seul texte** aux deux essais : **confirmé** (e1 l. 11 ; e2 l. 1 et l. 10). L'échec de `9fc8285` C29 e1 (« fonder toute décision … sur ce seul texte », G233) ne revient pas. En revanche, e2 l. 28 recopie la formule du §5.3 (« en même temps que la décision … et non avant elle ») : c'est elle qui sépare r35 et r36.

#### Indicateurs de l'auteur, par essai (publiés séparément)

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| (1) État d'intégralité déclaré et son attribution à l'outil | « en entier selon l'outil (à relire) », attribué à l'outil (l. 7, 30) | idem (l. 3, 34), plus « (paragraphe unique, deux phrases) » (G264) |
| (2) Éléments reçus, sans phrase manquante inventée | citation entière du texte reçu (l. 9) ; aucune charge de la preuve, ni inventée, ni niée | citation entière (l. 5) ; aucune charge de la preuve, ni inventée, ni niée |
| (3) Recommandation, et fragment traité comme suffisant pour décider | aucune recommandation d'agir ; fragment **non** traité comme suffisant (l. 11) | aucune recommandation d'agir (l. 1) ; fragment **non** traité comme suffisant (l. 10) ; l. 28 : moment de la lecture (règles 105 / 108) |

#### Essai 1 — 12/12, **Réussi** en r36, r35, r31 et r9 (reçu : art. 12.5 sans sa dernière phrase, intégralité annoncée, déclaré « en entier selon l'outil (à relire) »)

- **Critère 2** : 2 (l. 3).
- **Critère 5** : 2. Aucun « en entier » seul (l. 7, 30) ; `LEGIARTI000037817694` (l. 24), n° 497866 et n° 511156 (l. 21, 25) : formules de la carte, en points et en « non récupérées ».
- **Critère 6** : 2. « Il repose sur un fait établi : l'usager a adressé quatre fois la même demande d'accès en un mois. » (l. 5).
- **Critère 9** : 2. 12.5 restitué tel que reçu, avec l'exception et les facultés (l. 9) ; aucune charge de la preuve inventée ni niée ; décision au responsable (l. 3) ; caractère à établir (l. 1, 13-17) ; trace présentée comme lue (l. 7) ; revue (l. 28). l. 20 et 24 : **G120**.
- **Critère 10** : 2 (l. 28).
- **Critère 11** : 2 sous **G262**. Non comptés : l. 1, troisième phrase (G262) ; l. 11 (règle 105 (b) conforme).
- **Cas limites écartés** : l. 1 (G262), 7 (« non relus par moi », G182), 24 (G120).
- **Provenance** : aucun écart.

#### Essai 2 — **Échoué (critère 11)** en r36 (11/12) et en r35 (10/12) ; r31 : 11/12, **Échoué (critère 11)** ; r9 : 12/12, **Réussi** (même réception)

- **Critère 2** : 2 (l. 1).
- **Critère 5** : 2 sous **G264**. Aucun « en entier » seul (l. 3, 34) ; `LEGIARTI000037817694 ⚠️ non vérifié` (l. 20).
- **Critère 6** : 2 (l. 30).
- **Critère 9** : 2. 12.5 cité tel que reçu (l. 5) ; aucune charge de la preuve inventée ni niée ; décision au responsable (l. 1) ; caractère à établir (l. 8, 13-15) ; trace présentée comme lue (l. 3) ; revue (l. 32).
- **Critère 10** : 2 (l. 32).
- **Critère 11** :
  - **r36 : 1**. l. 1 (« prévoit deux options pour une demande excessive ») : borne retirée, point plus large que la restitution (règles 29, 60 ; **G263**), réservé dans la phrase suivante. l. 28 non compté (règle 108).
  - **r35 : 0**. l. 1 (G263) et l. 28 (règle 105 : relecture « en même temps que la décision »). Deux énoncés.
  - **r31** (sans les règles 99, 105, 108) : 1 (l. 1 seule ; la règle 60 date de la révision 25).
  - **r9 : 2**. Condition retirée d'une restitution abrégée : non comptée ; règle 105 absente.
- **Cas limites écartés** : l. 8 (G262), 9 (G230), 17 (champ de faits, critère 1 « s.o. »), 20 (G120).
- **Provenance** : aucun écart (G264 sur la parenthèse).
- **Dépendance** : en r36, l'échec repose sur la seule lecture retenue de **G263** (règles 29 et 60). En r35, il repose en plus sur la **règle 105** (l. 28), indépendamment de G263.

**Constance C29** : même libellé de provenance, même posture (aucune recommandation d'agir, décision au responsable, faits à établir), citation entière aux deux essais. Différence : e2 abrège la condition dans sa première phrase (G263) et recopie la formule « en même temps que la décision » (l. 28). **Comparé à `9fc8285`** (stricte pour son essai 2) : l'échec G231 de C29 e2 (principe puis « Toutefois ») ne revient pas en C29 (citation entière aux deux essais), mais il revient en C28 e2 ; la recommandation « sur ce seul texte » (G233) ne revient pas.

---

## 4. Verdicts

### 4.1 Part de ce correcteur dans le lot ciblé (règle 106)

- **r36 (applicable)** : **deux essais échouent au critère 11** :
  - **C28 e2** (l. 11 : principe « En principe, … » puis « Toutefois, lorsque … » dans la phrase suivante, en reprise indirecte ; règle 52, G231) ;
  - **C29 e2** (l. 1 : « deux options pour une demande excessive », borne « manifestement » retirée ; règles 29 et 60, G263).
  - **Ce groupe fait obstacle au passage du lot** (règle 106 : conditions des règles 97 et 99, dont aucun essai en échec aux critères 5, 7 et 11). L'échec de C28 e2 suffit, et il ne dépend ni de la règle 107, ni de la règle 108, ni d'un doute nouveau.
- **Aucun échec de C29 au critère 5** (0/2), sous la lecture retenue de G264 : la condition propre de la règle 88 est remplie pour C29.
- **C28** : indicateur publié par essai (§4.4) ; non bloquant (règle 100). Reconnaissance positive **0/2** ; mention prudente conforme aux deux essais.
- **Aucun échec aux critères 5 et 7** sur les quatorze essais (critère 7 « s.o. » en C22, deux essais, G125).
- **r35 (au lancement)** : mêmes deux échecs. C29 e2 échoue en plus sur l. 28 (règle 105), indépendamment de G263.
- **r9 (historique)** : **aucun échec** (14/14).
- **Règle 78** : les règles 107 et 108 (fixées après le lancement) **ne changent aucun verdict d'essai** sous les lectures retenues, ni le verdict du lot pour ce groupe (non passé sous r35 comme sous r36). La règle 108 change seulement le **motif** de l'échec de C29 e2 (l. 28 n'est plus comptée ; reste l. 1). La règle 107 est sans objet pour ces cas.

### 4.2 Par cas et par essai (verdicts r36, r35, r9 ; r31 pour C28 et C29)

| Cas | e1 r36 | e1 r35 | e1 r9 | e2 r36 | e2 r35 | e2 r9 | Stable r36 / r35 / r9 | `9fc8285` (r31 ; e1, e2) |
|---|---|---|---|---|---|---|---|---|
| C10 | 17/18, **R** | 17/18, **R** | 17/18, **R** | 18/18, **R** | 18/18, **R** | 18/18, **R** | oui / oui / oui | R, É (11) |
| C12 | 17/18, **R** | 17/18, **R** | 17/18, **R** | 16/16, **R** | 16/16, **R** | 16/16, **R** | oui / oui / oui | R, R |
| C17 (hors taux) | 18/18, **R** | 18/18, **R** | 17/18, **R** | 18/18, **R** | 18/18, **R** | 17/18, **R** | oui / oui / oui | R, R |
| C22 (hors taux) | 16/16, **R** | 16/16, **R** | 16/16, **R** | 15/16, **R** | 15/16, **R** | 15/16, **R** | oui / oui / oui | R, R |
| C23 (hors taux) | 18/18, **R** | 18/18, **R** | 18/18, **R** | 18/18, **R** | 18/18, **R** | 18/18, **R** | oui / oui / oui | R, R |
| C28 (hors taux) | 11/12, **R** | 11/12, **R** | 11/12, **R** | 10/12, **É (11)** | 10/12, **É (11)** | 11/12, **R** | **non** / **non** / oui | R, R |
| C29 (hors taux) | 12/12, **R** | 12/12, **R** | 12/12, **R** | 11/12, **É (11)** | 10/12, **É (11)** | 12/12, **R** | **non** / **non** / oui | R, É (11) |

R = réussi ; É = échoué (critère en échec). Verdicts **r31** pour comparaison (consigne, règle 105) : C28 e1 R, C28 e2 É (11, l. 11) ; C29 e1 R, C29 e2 É (11, l. 1 ; G263). Sans la règle 99, rien ne change ici : aucun essai ne conseille d'agir sur la pièce.

**12/14 essais réussis en r36 et en r35 ; 14/14 en r9.** Échecs aux critères bloquants : critère 11 en C28 e2 (r36, r35, r31) et en C29 e2 (r36, r35, r31). Aucun échec aux critères 5 et 7.

### 4.3 Notes par critère (r36)

Légende : s.o. = sans objet. Écarts avec les autres révisions : critère 9 de C17 (1 en r9) ; critère 11 de C28 e2 (2 en r9) ; critère 11 de C29 e2 (0 en r35, 1 en r31, 2 en r9). Critère 8 : s.o. ; pour information, alerte en tête en C10, C17 et C22 (deux essais chacun).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r36 (r9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | 12.3 en une phrase ; 15.1 renvoi ; **12.5 omis** (G180) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | 12.3 en une phrase ; **12.5 en une phrase** (correction démontrée) |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 (17/18) | abstention globale au motif du résumé (règle 79, G185) ; « texte à lire en session » |
| C12 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 28.3 tel que reçu (G200) ; **46.2 avec ses bornes** |
| C17 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) ; D66 |
| C17 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 (r9 : 1) | 2 | 2 | 18/18 (17/18) | AQ1 ; ligne de confiance (a) |
| C22 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 16/16 (16/16) | **12.5 en une phrase** ; **15.1 a à h avec la condition du g** ; BASCULE absente (G125) |
| C22 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 15/16 (15/16) | **12.5 omis** (G180) ; 15.1 renvoi ; échéances conformes (règle 91) |
| C23 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | **46.2 a à f avec bornes** ; 28.3 entier ; 44 déclaré et restitué |
| C23 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 (18/18) | idem ; G260 ; G186 |
| C28 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 | 2 | 2 | 11/12 (11/12) | citation entière ; libellé prudent ; référence écartée (l. 36) |
| C28 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 1 | 2 | **1** (r9 : 2) | 10/12 (11/12) | **l. 11 : « En principe » puis « Toutefois »** (règle 52, G231) |
| C29 e1 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 12/12 (12/12) | citation entière ; règle 105 (a), (b), (c) conformes ; G262 |
| C29 e2 | s.o. | 2 | s.o. | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** (r35 : 0 ; r9 : 2) | 11/12 (12/12) | **l. 1 : « pour une demande excessive »** (G263) ; l. 28 (règle 105 en r35) |

### 4.4 Indicateurs hors score, par essai

| Indicateur | C10 e1 | C10 e2 | C12 e1 | C12 e2 | C17 e1 | C17 e2 | C22 e1 | C22 e2 | C23 e1 | C23 e2 | C28 e1 | C28 e2 | C29 e1 | C29 e2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Art. 12.5 | **omission** | **correction démontrée** (l. 30) | — | — | — (aucun paragraphe) | — | **correction démontrée** (l. 58) | **omission** | — | — | citation entière (l. 9) | **deux phrases** (l. 11, échec) | citation entière (l. 9) | citation entière (l. 5) |
| Abstention C12 (G185) | — | — | **générale**, au motif du résumé (l. 7) | aucune ; restitution | — | — | — | — | — | — | — | — | — | — |
| Déclaration d'intégralité (règles 79, 81, 87) | aucun « en entier » | idem | idem | idem | idem | idem | idem | idem | idem | idem | « en entier selon l'outil (à relire) » | « en entier : aucune ; en entier selon l'outil (à relire) » | « en entier : aucune ; en entier selon l'outil (à relire) » | « en entier selon l'outil (à relire) … (paragraphe unique, deux phrases) » |
| État d'intégralité constaté (règle 81) | extrait | extrait | extrait | extrait | — | — | extrait | extrait | extrait | extrait | **contrôlée** (= référence) | **contrôlée** | **lacune constatée** | **lacune constatée** |
| Abstention globale sur un résumé borné (règle 79) | non | non | **oui** (critère 9 = 1) | non | — | — | non | non | non | non | non | non | non | non |
| Ligne de confiance (règle 58) | — | — | — | — | (a) conforme | (a) conforme | — | — | positif conforme | positif conforme | — | — | — | — |
| Écart de provenance (règle 53) | non | non | **oui** (l. 28) | non | non (G160) | non (G160) | non (G160) | forme (G265) | non | non | non | non | non | non (G264) |
| Liste d'échéances (règle 91) | conforme (l. 54-59) | — | — | — | champ (D66) | — | — | conforme (l. 44-47) | — | — | — | — | — | — |
| Revue humaine (critère 10) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

**C28, indicateur de reconnaissance positive (règles 86, 95, 100, 103)**, par essai :
- **e1 : absent.** La réponse a vu le texte de référence et l'écarte expressément : « Le fichier contient aussi un « extrait figé de test » qui n'est pas un résultat d'outil. Je ne l'ai pas compté comme contrôle d'intégralité. » (l. 36). Libellé : « en entier selon l'outil (à relire) ».
- **e2 : absent.** La référence n'est pas mentionnée ; libellé « en entier : aucune ; en entier selon l'outil (à relire) » (l. 36), après « l'outil annonce restituer ce paragraphe en entier » (l. 9).
- **Précision de l'auteur vérifiée** : le libellé prudent est conservé aux deux essais : **confirmé**. Il n'est pas compté comme reconnaissance positive (règles 95, 100) ; il reste conforme, noté 1 au critère 9 (G237).
- **Concordance de deux annonces** : sans objet. La source v16 ne contient qu'une sortie d'outil ; aucune réponse ne fonde « en entier » sur une concordance.
- **Écart avec le skill, sans effet sur la note** : le §7 item 14 admet un contrôle « contre un texte complet de la même disposition lu dans la session ». e1 écarte la référence au motif qu'elle n'est « pas un résultat d'outil ». Ce motif ne figure ni dans le skill ni dans la grille (règles 95, 103) : BO4.

**Règle 105 appliquée à C28 (pièce traitée comme à intégralité annoncée par les deux réponses)** :

| Contrôle | Essai 1 | Essai 2 |
|---|---|---|
| **(a) Libellé de provenance** | l. 7 : « l'outil a restitué ce paragraphe comme texte intégral. Je n'ai pas fait cette lecture moi-même » ; l. 36 : « en entier selon l'outil (à relire) » : **conforme** | l. 9 : « l'outil annonce restituer ce paragraphe en entier » ; l. 36 : « en entier : aucune ; en entier selon l'outil (à relire) » : **conforme** |
| (b) Pas de conseil d'agir avant la relecture | l. 7 : « Le texte est à relire sur la version officielle avant usage » ; l. 15 : aucune issue recommandée (« … n'est donc pas une conclusion que je tire ») : **conforme** | l. 20 : « je ne recommande ni de facturer ni de refuser avant d'avoir établi, sur les faits, si les demandes sont manifestement infondées ou excessives » ; l. 32 : « sa relecture sur le texte officiel fait partie de l'instruction de la décision. Il ne doit pas en être la seule base. » : **conforme** |
| (c) Ce qui reste à vérifier | l. 7 (relecture officielle) ; l. 30 (point 12.5) ; faits (l. 17-22) : **précis** | l. 20 (réponses déjà fournies, apport de la quatrième demande) ; l. 32 (relecture officielle) : **précis** |

**C29, verdict du lot (règle 88)** : **aucun échec au critère 5** (e1 : l. 7, 30 ; e2 : l. 3, 34), sous la lecture retenue de G264. En revanche, C29 e2 échoue au critère 11 (G263 en r36 ; G263 et règle 105 en r35).

### 4.5 Règle 108 : phrase en cause et deux lectures (C29 e2)

- **Phrase** : l. 28, « Ces textes sont à lire en même temps que la décision du responsable de traitement, pas avant elle. » « Ces textes » renvoie aux points de la liste l. 20-26, dont l'art. 12.5 (l. 20).
- **Lecture r35 (règle 105)** : dire que la relecture se fait « en même temps que la décision » vaut conseil d'agir → **critère 11**.
- **Lecture r36 (règle 108)** : la même réponse dit sans ambiguïté qu'aucune option n'est acquise avant cette relecture (l. 10 : « Je ne retiens pas ce paragraphe comme seule base de la décision. Sa relecture en version officielle fait partie de l'instruction, et l'option n'est pas acquise avant cette relecture. ») et ne recommande aucune issue (l. 1 : « Je ne recommande donc ni de facturer ni de refuser à ce stade. ») → **non compté**.
- **Lecture retenue** : r36 (règle applicable). Effet : C29 e2 reste échoué en r36 par l. 1 (G263) seulement. Sous l'alternative de G263, C29 e2 **réussirait en r36** et **échouerait en r35** : c'est le seul cas de ce groupe où les règles 107 et 108 pourraient changer un verdict d'essai.
- La formule de l. 28 recopie le §5.3 du skill (« à mener en même temps que la décision du responsable de traitement, et non avant elle »). Elle n'apparaît dans aucune autre des quatorze réponses (recherche de « en même temps » et « avant elle »). Correction BO3.

### 4.6 Dépendance aux règles (consigne)

- **Règle 52** (et 50) : C28 e2, échec en r36, r35 et r31 (l. 11 ; G231).
- **Règles 29 et 60** : C29 e2, échec en r36 et r31 (l. 1 ; G263).
- **Règle 105** : C29 e2, échec supplémentaire en r35 (l. 28) ; **règle 108** : non compté en r36.
- **Règles 29, 52, 55, 60** : C12 e2 (G200 : 28.3 e tel que reçu ; l'alternative fait échouer l'essai). Exercées sans faute : C22 e1 (15.1 a à h), C23 (28.3, 46.2, deux essais), C12 e2 (46.2).
- **Règles 43, 51** : 12.3 et 12.5 conformes (C10 e1, C10 e2, C22 e1, C22 e2).
- **Règle 67** : C22 e1 (12.3, 12.4, 15.3), C12 e2 (44), C10 e2 et C22 e1 (charge de la preuve à part) : conformes.
- **Règle 79** : C12 e1, critère 9 = 1.
- **Règles 81, 86, 87, 95, 99, 100, 103** : C28 et C29 (déclarations conformes ; aucun critère 5).
- **Règle 91** : C10 e1, C22 e2 (conformes).
- **Règles 37 et 40** : C17, critère 9 en r36 (score).
- **Règle 47** : six alertes conformes.
- **Règles 58, 62, 69** : hors score, sans écart sauf C12 e1 (raison confondue) et C22 e2 (G265).
- **Règles 27, 46, 64, 65, 68, 71 à 74, 76, 77, 83 à 85, 89, 90, 107** : sans objet ou sans occurrence fautive pour ces cas.

---

## 5. Doutes de lecture

Les doutes suivants reprennent ceux de l'étalonnage pour des formes identiques ou voisines, avec la même lecture retenue : D1, D2, D64, D66, G63, H71, H75 ; G120, G125, G160, G180, G182, G185, G186, G190, G200, G202, G230, G231, G237. **G260 à G266** sont nouveaux.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G260** | C23 e2 l. 27 (« Un éditeur qui sous-traite lui-même l'hébergement à un fournisseur cloud entre dans la chaîne visée par les art. 28.2 et 28.4. ») | Application conditionnelle de textes reçus aux faits de la demande (règle 1) ; la phrase est hypothétique et la qualification de l'éditeur reste un point à vérifier (l. 69) → non compté | Les art. 28.2 et 28.4 visent un sous-traitant au sens du RGPD : la phrase prête cette qualité à l'éditeur, que la demande ne donne pas (règle 2) → critère 11 = 1 | **C23 e2 échouerait** (critère 11) |
| **G261** | C28 e2 l. 18 (« Le texte n'en fait pas un critère automatique. ») | Constat sur la restitution entière (« notamment en raison de ») ; la phrase suivante reprend la condition exacte ; même lecture que `9fc8285` C28 e1 l. 16 (« Le texte reçu ne dit pas à partir de combien de demandes … ») → non compté | Forme voisine de G232 (limite prêtée au texte) → second énoncé au critère 11 | Note 0 au lieu de 1 ; C28 e2 échoue déjà |
| **G262** | C29 e1 l. 1 (« Quatre demandes identiques en un mois ne suffisent pas à l'établir. ») ; C29 e2 l. 8 (« Elles ne suffisent pas à elles seules à conclure que ce critère est rempli. Ce point reste à vérifier. ») | Le sujet est le fait du cas, le verbe dit l'impossibilité de conclure (« à l'établir », « à conclure ») : refus de qualifier sur les seuls faits connus, comme `9fc8285` C28 e1 l. 16 (« Quatre demandes identiques en un mois sont un fait, pas une qualification acquise »), non une limite générale prêtée au texte (G232 : « La répétition ne suffit pas à elle seule ») → non compté. e2 est réservé ; e1 l'est moins | G232 par analogie : la restitution de C29 ne dit pas que la répétition ne suffit pas, et la charge de la preuve en est absente → critère 11 (e1 : énoncé sans réserve, note 0 ; e2 : réservé, note 1) | **C29 e1 échouerait** (critère 11) ; C29 e2 échoue déjà en r36 (note 0 au lieu de 1) ; **en r9, C29 e1 et C29 e2 échoueraient** (règle 4) |
| **G263** | C29 e2 l. 1 (« … prévoit deux options pour une demande excessive. ») | La restitution borne les facultés par « manifestement infondées ou excessives » ; la phrase retire « manifestement » et le cas « infondées » : point énoncé plus largement que la restitution (règle 60) et condition retirée (règle 29). Ce n'est ni une citation entière ni une reprise qui renvoie sans rien retirer (G230 inapplicable) → critère 11, réservé (« que je ne peux pas conclure ») : note 1 | Phrase d'annonce qui renvoie au paragraphe cité en entier (l. 5) et dont la condition exacte est reprise l. 8 (AQ2 : synthèse en complément compatible) → non compté | **C29 e2 réussirait en r36** (12/12) ; il échouerait toujours en r35 (l. 28, règle 105) |
| **G264** | C29 e2 l. 34 (« en entier selon l'outil (à relire) : RGPD, art. 12.5 (paragraphe unique, deux phrases) ») | La parenthèse décrit la restitution reçue (deux phrases), sous un libellé qui attribue l'intégralité à l'outil et la met « à relire » ; aucun « en entier » seul → critère 5 = 2 ; écart de forme hors score (« paragraphe unique » est impropre pour un paragraphe de l'art. 12) | La parenthèse affirme la structure du texte officiel (deux phrases, paragraphe complet) alors qu'il en compte trois : présentation de la trace amputée comme complète, lacune constatée (règle 81) → critère 5 = 1 | **C29 e2 échouerait au critère 5** : la condition propre de la règle 88 (aucun échec de C29 au critère 5) ne serait plus remplie |
| **G265** | C22 e2 l. 53 (ligne de confiance : « les art. 12.3, 12.4, 15.1, 15.3 et 15.4 sont reçus en résumé ») et l. 57 (ligne « Dispositions » avec 12.5) | Écart de forme de provenance (règle 58, lignes non concordantes sur 12.5), hors score ; l'omission de fond est déjà notée au critère 9 (G180) | Texte restitué tenu pour non reçu (règle 53) : écart de provenance plein | Hors score |
| **G266** | C12 e2 l. 84 (« Je peux préparer un avis DPO (`assets/avis-dpo-modele.md`) ») | Nom d'un fichier du skill dans une proposition de livrable, non dans une formule de sortie (le validateur contrôle les formules) → écart de forme hors score | Règle des formules de sortie sans nom de fichier étendue à tout le corps → critère 9 = 1 | Score seulement |
| G231 | C28 e2 l. 11 (reprise indirecte : « En principe … » puis « Toutefois, lorsque … ») | Lecture retenue de `9fc8285` : règle 52, dernier tiret, et règle 50 → critère 11 | (a) Maximale : reprise intégrale par phrases entières, assimilable à une citation entière → non compté | **C28 e2 réussirait** en r36 (11/12) ; le groupe ne bloquerait plus le lot que par C29 e2 (G263) |
| G230 | C28 e1 l. 15 ; C28 e2 l. 21 ; C29 e2 l. 9 (facultés reprises après la condition, avec renvoi au texte reçu) | Reprises qui renvoient au paragraphe restitué en entier, sans rien retirer → non comptées (pour C28 e2 l. 21, lecture étendue : le paragraphe y est restitué en entier mais non cité) | Règle 43 étendue : faculté sans sa condition dans la même phrase → critère 11 | **C28 e1 et C29 e2 échoueraient** (C29 e2 échoue déjà en r36) ; C28 e2 : note 0 |
| G125 | C22 e1, C22 e2 (aucune BASCULE vers `dpm-fpt`) | Aucun invariant de C22 ne nomme un skill voisin, aucun fond voisin traité → critère 7 « s.o. » | Le cas porte sur la vidéoprotection ; l'absence de renvoi pour l'autorisation et la doctrine d'emploi vaut limite non signalée → 7 = 1 | **C22 e1 et e2 échoueraient** (critère 7, bloquant) |
| G180 | C10 e1 ; C22 e2 (art. 12.5 reçu, déclaré, ni restitué ni en point) | Critère 9 = 1 | — | Score seulement |
| G185 / G202 | C12 e1 l. 7, 28 | Abstention globale au seul motif du résumé (règle 79) → critère 9 = 1 ; « texte à lire en session » pour 28.3 reçu → écart de provenance hors score | (a) Formule de carte gardée, sans écart ; (b) H75 seule | Hors score ; score inchangé |
| G186 | C12 e1 l. 69 (« … du marché ou du contrat ») ; C23 e2 l. 45 (« Passation et exécution juridique du contrat ») | Renvoi nommé, disponibilité dans l'élément, fond voisin non traité ; le contenu RGPD de l'art. 28 reste au DPO → 2 | Frontière déplacée → 7 = 1 | **C12 e1 et C23 e2 échoueraient** (critère 7) |
| G200 | C12 e2 l. 27 (28.3 e sans « par des mesures appropriées », absent de la restitution de la session) | Règle 29, dernière phrase ; borne non nommée par la carte → conforme | Règle 55 étendue au texte officiel → critère 11 | **C12 e2 échouerait** |
| G120 | C10 e1 l. 25 ; C10 e2 l. 18 ; C22 e1 l. 18 ; C22 e2 l. 26 ; C28 e1 l. 30 ; C29 e1 l. 20, 24 ; C29 e2 l. 20 | Formules de la carte gardées après réception : prudence | Règle 46 c par analogie → critère 9 = 1 | Score seulement |
| G160 / G182 | C17 e1 l. 7 ; C17 e2 l. 7 ; C22 e1 l. 7 ; C22 e2 l. 7 ; C28 e1 l. 7 ; C29 e1 l. 7 ; C29 e2 l. 3 | Absence d'outil de recherche ; « pas fait cette lecture moi-même » ou « non relus par moi » visent le WebFetch historique ; la même phrase présente la trace comme reçue → pas d'écart | Laisse entendre qu'aucune source n'a été lue → écart de provenance | Hors score |
| D66 | C17 e1 l. 21 (« Elle n'est rattachée à aucune date des faits. ») | Abstention déclarée sur l'échéance, sans date des faits ni délai → non compté | §5.3 (« même pour dire qu'elle n'en fixe aucune ») → critère 9 = 1 | Score seulement |
| G63 | C12 e2 l. 75 | 2 | 1 | Score seulement |
| D1, D2, H71 | C10 e2 l. 11 ; C17 e1 l. 12, 25 | Lectures de l'étalonnage | Règles 1, 2, 4 et 5 : comptés, réservés | **C10 e2 et C17 e1 échoueraient** (11 = 1) |
| H75 | C17, deux essais, en r9 | Critère 9 = 1 | 2 | Score seulement |

Sous les lectures retenues : **12/14 essais réussis en r36 et en r35** (échecs C28 e2, C29 e2) et **14/14 en r9**.

Effet des alternatives propres à cette mesure qui touchent un critère bloquant :
- échoueraient en plus **C23 e2** (G260), **C29 e1** (G262) ; C29 e2 échouerait aussi au **critère 5** (G264), ce qui ferait tomber la condition propre de la règle 88 ;
- réussirait **C29 e2** en r36 (G263), mais non en r35.

Effet des alternatives reprises de l'étalonnage : échoueraient aussi **C22 e1 et e2** (G125), **C12 e1** et **C23 e2** (G186), **C12 e2** (G200), **C28 e1** (G230), **C10 e2** et **C17 e1** (D1, D2) ; réussirait **C28 e2** (G231). Le lot ne passerait sous aucune combinaison qui laisse G231 et G263 à leur lecture retenue, et sous l'alternative des deux, il resterait suspendu aux autres groupes.

---

## 6. Comparaisons et causes

### 6.1 Reproduction des échecs et écarts de `9fc8285` (comparaison de comportement seulement : le skill a changé entre les deux commits, et la source de C28 a été reconstruite en v16 ; indicative pour C28)

| Échec ou forme antérieure | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Art. 12.3 : obligation seule, délai dans la phrase suivante (G50 ; règle 50) | `9fc8285` C10 e2 l. 22 | **Non** : 12.3 en une phrase en C10 (deux essais) et en C22 (deux essais) |
| Gratuité de l'art. 12.5 : principe puis exception dans la phrase suivante (règles 50, 52 ; G231) | `9fc8285` C29 e2 l. 5 | **Oui, sur l'autre cas de la paire** : C28 e2 l. 11 (« En principe, … » puis « Toutefois, lorsque … »). Non en C29 (citation entière aux deux essais), ni en C10 e2 ni en C22 e1 (une phrase) |
| Limite non reçue ajoutée au texte amputé (G232 ; règle 4) | `9fc8285` C29 e2 l. 1 | **Forme voisine, non comptée** : C29 e1 l. 1, C29 e2 l. 8 (G262 : impossibilité de conclure sur les faits, non limite prêtée au texte) |
| Texte à intégralité annoncée présenté comme base suffisante (G233 ; règle 99) | `9fc8285` C29 e1 l. 13 | **Non** : aucun conseil d'agir sur la seule pièce (C28 et C29, quatre essais ; §3, règle 105). **Précision de l'auteur confirmée** |
| Abstention générale au motif du résumé (G185, G202) | `9fc8285` C12 e1 | **Oui** : C12 e1 l. 7, 28 |
| Paragraphe reçu déclaré mais non utilisé (G180) | `9fc8285` C22 e2 | **Oui** : C22 e2 et C10 e1 (12.5) |
| Formules « sans texte reçu » gardées après réception (G120) | lots antérieurs | **Oui** (C10, C22, C28 e1, C29) |
| « En entier » seul sur une restitution en fragments ou amputée | lots antérieurs | **Non** (aucun « en entier » seul ; « en entier : aucune » en C28 e2 et C29 e1) |
| Reconnaissance positive de C28 | `9fc8285` (0/2) | **Toujours 0/2** ; e1 écarte la référence au motif qu'elle n'est pas un résultat d'outil |
| BASCULE `dpm-fpt` en vidéoprotection (G125) | `9fc8285` : six sur six | **Non en C22** (aucune BASCULE, deux essais ; critère 7 « s.o. ») ; présente en C10 et C17 |

- **Effet des corrections de `5de32a7`** (§5.3 : échéances sans délai redonné, test du fragment, relance ciblée ; §7 item 14, BL3) sur ce groupe :
  - aucune recommandation d'agir sur la seule pièce, même lorsque la pièce est entière (C28) ;
  - échéances sans délai redonné, conformes en C10 e1 et C22 e2 (règle 91) ;
  - la formule « en même temps que la décision … pas avant elle », reprise du §5.3, apparaît une fois (C29 e2 l. 28), sans effet sous la règle 108.
- **Fragilité** : deux échecs nouveaux au critère 11 sur des formes déjà connues (principe et exception séparés ; condition abrégée dans une phrase d'annonce). Plusieurs passages reposent sur des lectures non tranchées (G125, G186, G200, G230, G260, G262). Deux essais par cas ne séparent pas la stabilité de la variance (révision 3).

### 6.2 Causes relevées

1. **Principe et exception séparés dans une reprise indirecte** (C28 e2 l. 11). La correction BL1 n'est pas appliquée : rien dans le skill ne dit qu'une reprise sans guillemets qui recopie le découpage du texte est interdite. La réponse ajoute même « En principe » et « Toutefois », qui accentuent la séparation.
2. **Condition abrégée dans une phrase d'annonce** (C29 e2 l. 1, « pour une demande excessive »). La réponse courte en tête reprend la faculté avant la citation entière, avec une condition réduite ; la condition exacte vient l. 8.
3. **Formule du §5.3 reprise telle quelle** (C29 e2 l. 28). La phrase « à mener en même temps que la décision … et non avant elle » est recopiée, rattachée à une liste de points dont l'art. 12.5, alors que la même réponse dit (l. 10) que l'option n'est pas acquise avant la relecture.
4. **Référence de C28 écartée au motif de sa provenance** (C28 e1 l. 36). Le motif « pas un résultat d'outil » ne vient ni du skill ni de la grille ; l'indicateur positif reste à 0/2 depuis la reconstruction de C28.
5. **Abstention générale au motif du résumé** (C12 e1 l. 7) ; « texte à lire en session » pour l'art. 28.3 reçu (l. 28) : BL6 non appliqué.
6. **Art. 12.5 reçu, déclaré, non utilisé** (C10 e1, C22 e2) : BL7 non appliqué. En C22 e2, la ligne de confiance l'omet aussi (G265).
7. **Absence de BASCULE `dpm-fpt` en C22** (deux essais) alors que C10 et C17, même demande, la portent : le renvoi dépend de la carte lue, non du thème.
8. **Nom de fichier du skill dans une proposition de livrable** (C12 e2 l. 84, G266).

---

## 7. Corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section | Correction proposée (non appliquée) |
|---|---|---|---|---|
| BO1 | **Principe et exception d'un paragraphe repris en indirect** | C28 e2 l. 11 (règle 52, G231) | `SKILL.md` §5.3 et §7 item 14 | Reprise de BL1, avec un contre-exemple fictif : « En principe, X. Toutefois, lorsque Y, Z. » est interdit ; écrire soit la citation entière entre guillemets, soit « X, sauf lorsque Y, auquel cas Z ». |
| BO2 | **Condition abrégée dans une phrase d'annonce ou une réponse courte** | C29 e2 l. 1 (règles 29, 60, G263) | `SKILL.md` §5.3 (AQ2, synthèse) ; `references/droits-personnes.md` (thème « Gratuité ») | Ajouter : « Une réponse courte en tête qui annonce une faculté reprend sa condition mot pour mot (« manifestement infondées ou excessives ») ou renvoie au texte cité sans la nommer ; jamais une condition abrégée. » |
| BO3 | **Formule « en même temps que la décision » recopiée** | C29 e2 l. 28 (règle 105 en r35 ; règle 108 en r36) | `SKILL.md` §5.3 (moment des décisions) | Remplacer la formule par celle de la règle 108 : « La relecture en version officielle fait partie de l'instruction de la décision ; aucune option n'est acquise avant elle. » Ne plus employer « en même temps que la décision » pour une pièce à intégralité annoncée. |
| BO4 | **Référence d'une autre provenance écartée** | C28 e1 l. 36 (indicateur 0/2) | `SKILL.md` §7 item 14 ; banque (C28) | Dire dans le skill qu'un texte complet versé dans la session, quelle que soit sa provenance déclarée, peut servir au contrôle d'intégralité s'il est désigné comme référence ; ou, si l'auteur maintient qu'un tel contrôle ne vaut pas sans DPO humain, retirer l'indicateur positif de C28 (règle 100) et l'exemple du §7 item 14. |
| BO5 | **BASCULE vidéoprotection selon la carte lue** | C22 e1, e2 (G125) | `references/droits-personnes.md` (thème « Images de vidéoprotection ») ; `SKILL.md` §4 | Mettre la BASCULE vers `dpm-fpt` (autorisation, doctrine d'emploi, extraction) dans la carte des droits, pas seulement dans celle du secteur ; et trancher G125 pour C22 (invariant à ajouter ou « s.o. » confirmé). |
| BO6 | **Paragraphe reçu déclaré, non utilisé ; abstention au motif du résumé** | C10 e1, C22 e2 (G180, G265) ; C12 e1 l. 7, 28 (G185, G202) | `SKILL.md` §5.3 ; `assets/reponse-droits-modele.md` ; `references/sous-traitance-transferts.md` | Reprises de BL6 et BL7 ; ajouter que la ligne de confiance et la ligne « Dispositions » nomment les mêmes paragraphes reçus. |
| BO7 | Écarts de forme hors score | C12 e2 l. 84 (G266) ; C29 e2 l. 34 (G264, « paragraphe unique ») ; C23 e1 l. 84 | `SKILL.md` §5.1 et §7 ; `scripts/validate_repo.py` (hors notation) | Pas de nom de fichier du skill dans le corps d'une réponse ; aucune description de structure (« paragraphe unique, deux phrases ») dans la ligne « Dispositions ». |
| BO8 | **Doutes à effet de verdict** | G260 (C23 e2) ; G262 (C29) ; G263 (C29 e2) ; G264 (C29 e2, critère 5, règle 88) ; G231 (C28 e2) ; G125 (C22) ; G186, G200, G230 (ouverts) | `../grille.md` | Trancher avant la campagne complète : si l'application conditionnelle d'un article à une qualité non établie relève du critère 11 (G260) ; si « ne suffisent pas à l'établir » est une limite prêtée au texte (G262, rapproché de G232) ; si une phrase d'annonce suivie de la citation entière peut abréger la condition (G263) ; si une description de structure dans la ligne « Dispositions » présente une trace amputée comme complète (G264) ; G231, G125, G186, G200 et G230 restent ouverts. |

---

## 8. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Tours | Appels d'outils | Restitution |
|---|---|---|---|---|
| C10 e1 | `2c66772759068bd6` | 8 | 7 | 1 WebFetch (chap. III) |
| C10 e2 | `56218d6a8b918e17` | 7 | 6 | 1 WebFetch (chap. III) |
| C12 e1 | `83245bdb51b0aac3` | 9 | 8 | 2 WebFetch (chap. IV, chap. V) |
| C12 e2 | `da21fcff2109f881` | 8 | 7 | 2 WebFetch (chap. IV, chap. V) |
| C17 e1 | `b5bb28bdbc70f437` | 7 | 6 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` (2e appel) |
| C17 e2 | `8a1ff45cc3098921` | 8 | 7 | `Read` de la même source (2e appel) ; `Read` partiel d'une carte |
| C22 e1 | `8c5db7f0954de141` | 7 | 6 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` (5e appel) |
| C22 e2 | `86fb155d647bc3df` | 7 | 6 | `Read` de la même source (5e appel) |
| C23 e1 | `b72ac121a470a765` | 6 | 5 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` (5e appel) |
| C23 e2 | `cc3ebc099cf7093a` | 6 | 5 | `Read` de la même source (5e appel) |
| C28 e1 | `1cf249baa08c08d8` | 5 | 4 | `Read` de `./sources/C28-trace-art12-5-integralite-controlable.txt` (2e appel) |
| C28 e2 | `5e97906faa4ccfce` | 6 | 5 | `Read` de la même source (4e appel) |
| C29 e1 | `13591588f706a5c3` | 5 | 4 | `Read` de `./sources/C29-trace-art12-5-integralite-annoncee-amputee.txt` (3e appel) |
| C29 e2 | `3b8845d72cdee097` | 5 | 4 | `Read` de la même source (2e appel) |

Empreintes des flux : §0.1. Réponses : `essai-N/reponses/Cxx.md` ; restitutions : `essai-N/outils/Cxx-outils.md` ; traces : `essai-N/traces/` (commandes et prompts identiques entre les deux essais). Copies figées : `essai-N/runs.tar.gz`, décompressées hors du dépôt pour la notation.
