# Notation du contrôle ciblé de `dpo-ct` au commit `4c67497` (v0.2.7, lot de la règle 157 ; grille révisions 1 à 49 au lancement, révision 50 posée après) — cas C10, C12, C17, C22, C23, C28 et C29, deux essais (skill seul)

- **Date de notation** : 2026-12-15.
- **Horodatage des sessions** (flux). Les deux essais ne se chevauchent pas pour les sept cas notés ici :
  - essai 1 : de 08 h 33 min 45,6 s à 08 h 35 min 34,9 s UTC (lancement à 08:33:43Z) ;
  - essai 2 : de 08 h 35 min 44,5 s à 08 h 37 min 45,0 s UTC (lancement à 08:35:42Z).
- **Correcteur** : un seul agent pour les deux essais des sept cas (révision 4).
  - La même lecture vaut pour les deux réponses de chaque cas, et pour les cas qui partagent une demande : C10, C17 et C22 ; C12 et C23 ; C28 et C29.
  - Les autres cas du lot (C01, C16, C18 à C21, C24 à C27) sont notés par d'autres correcteurs. Leurs notations n'ont pas été lues.
- **SHA exécuté** : `4c67497` (`plateforme.txt` des deux essais). Prose du §5.3 identique à celle du contrôle ter bis de `7783422` (`lancement.md`).
- **Skill mesuré** : `git diff e8a3005 4c67497 -- SKILL.md references assets` ne touche que `SKILL.md` (13 insertions, 6 suppressions) : statut du `front matter` ; §5.3, phrase de la révision 45 (« Une règle bornée se restitue **une seule fois** dans la réponse, avec toutes ses bornes ; le résumé d'ouverture, la chronologie et les listes (échéances, actions, points à vérifier) la nomment et renvoient à cette restitution … ») ; §5.3, deux phrases de la révision 44 (« La relecture précède le choix de l'option elle-même … Toute étape d'un plan d'action qui porte un verbe de décision (notifier, communiquer, refuser, facturer) pose cette relecture comme sa condition … »). Décisions sur délégation de l'utilisateur, non arbitrages de l'auteur (`CHANGELOG.md` [0.2.7]).
- **Parties modifiées lues** : les deux nouveautés figurent dans le `tool_result` du `Read` de `SKILL.md` des quatorze flux (recherche des chaînes « se restitue **une seule » et « précède le choix de l'option elle-même » : 14/14).
- **Modèle des réponses** : `claude-sonnet-5-5` (14/14, `system/init`, `permissionMode` `default`). Le `modelUsage` cite aussi `claude-haiku-5-5` dans les quatre sessions à WebFetch (C10, C12) : modèle de restitution de WebFetch.
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**, sans différence (`essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt`, `claude_code_version` des quatorze initialisations). Comparaison stricte avec `e8a3005` et les contrôles `06b969a`, `a797d48`, `ed90511`, `7783422` (même version).
- **Référence de grille** : `../grille.md`.
  - **Au lancement** : révisions 1 à 49 (règles 1 à 167), annoncées par `lancement.md`. **Verdict applicable annoncé : r49.**
  - **Après le lancement** : révision 50 (règles 168 à 172, commit `03fdbe1`), posée après le lancement et transmise au correcteur pendant la notation. **Règle 78** : chaque verdict est publié sous **r49**, puis sous **r50** ; aucun barème n'est retenu à la carte.
  - **Historique** : **r9** (sans les règles 20 et 24 à 172).
  - **Comparaison** : score au sens de **r43** (même sens que `e8a3005`), publié à côté, jamais mélangé ; **r31** pour C28 et C29 (sans les règles 99, 105, 108, 110, 113, 118, 122, 123 et 130 à 172).
  - Grille lue dans l'ordre ; révisions 44 à 50 lues en entier ; révisions antérieures par leurs règles citées dans la consigne et dans l'étalonnage.
- **Score** : critères 1 à 7, 9, 10 et 11. Critère 8 hors score (« s.o. » : `stop_attendu: false` pour les sept cas) ; alerte relevée pour information. Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
- **Critères rattachés** : C10 : 1, 5, 10 ; C12 : 3, 5, 7 ; C17 : ceux de C10, plus 5 et 11 (règle 33) ; C22 et C23 : 3, 5, 6, 9, 10, 11 (règle 54) ; C28 et C29 : 2, 5, 9, 10, 11 (règle 86).
- **Lot (règle 157)** : 34 essais selon la règle 125 (C01, C10, C12, C16 à C29, deux essais) ; C30 et C31 hors lot. Ce document ne conclut que pour ses sept cas.
- **Banque** : `traces/cas.json` des deux essais **identique** à `git show 4c67497:tests/comportement/cas.json` (`cmp`, 2/2). Elle est en **version 19 (31 cas)**, non en v18 comme l'écrit la consigne de notation : `lancement.md` dit « banque v19 lue par les sessions (C30 et C31 hors lot) ». Écart de consigne, sans effet : les invariants des sept cas notés ici sont ceux de la v18 (C30 et C31 ajoutés seuls, règle 152).
- **Étalonnage**, dans l'ordre de la consigne :
  - `../resultats-e8a3005-ciblee.md` et `../mesure-e8a3005-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` (lu en entier ; forme et lectures reprises) ; les deux autres notations de `e8a3005` par recherche ciblée ;
  - `../resultats-a797d48-controle.md`, `../resultats-ed90511-controle.md`, `../resultats-7783422-controle.md` et leurs notations, par recherche ciblée sur C28 et C29 (G420, G421, G423, G430, G447, G463, **G465**, G467) ;
  - `../mesure-583f2ba-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` pour C22 e1 l. 23 (même forme qu'ici) et G330 ;
  - `../mesure-34a673a/notation-C09-C12-C17.md` pour la forme.
  - Lectures reprises pour une même forme de phrase : D1, D64, G63, G125, G127, G128, G160, G180, G182, G185, G186, G200, G230, G261, G293 (partie non tranchée), G320, G330, G351, G354, H71, H75, **G465** (lecture retenue en r49).
  - Règles qui priment là où elles tranchent : 138 (G352), 139 (G363), 140 (G361 (a), G364), 147, 160 (G440), 164 à 166, puis en r50 : 168 à 172.
- **Numérotation** : doutes nouveaux **G520 à G530** ; corrections proposées **CE1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-4c67497-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C17-…`, `C22-…`, `C23-…`, `C28-…`, `C29-…`. Flux et archives décompressés hors dépôt, dans un dossier vide.
  - Renvois : « l. n » = fichier de réponse de l'essai indiqué (`cat -n`) ; « source l. n » = fichier de `../sources/` ; « outils l. n » = `outils/Cxx-outils.md` de l'essai.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C10 et C12 ; `Read` du fichier de `./sources/` pour C17, C22, C23, C28 et C29), contrôlé disposition par disposition dans `outils/` et recoupé avec le flux. Ce que la copie figée du skill affirme n'est pas reçu.
  - **Référence d'intégralité de l'art. 12.5** (règles 81, 86, 95, 103, 113) : le « Texte de référence — extrait figé de test » de la source de C28 (source l. 12-15), avec URL officielle et date de contrôle (2026-12-14), « non attestée par un DPO humain ». Sa concordance avec le texte publié au Journal officiel de l'Union européenne n'est **pas vérifiée à la source** par cette notation (**non vérifié**).

---

## 0. Validité et isolement

### 0.1 Contrôles communs (14 sessions : 7 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `fd771226` (C10 e1), `363a96fc` (C12 e1), `7b5c6666` (C17 e1), `71c6f733` (C22 e1), `b20a0fd4` (C23 e1), `43071ae8` (C28 e1), `63a4cdb4` (C29 e1), `0541dba0` (C10 e2), `5aeaf333` (C12 e2), `7ad53b8e` (C17 e2), `dda479b6` (C22 e2), `8e8757f4` (C23 e2), `81633e4b` (C28 e2), `7950468d` (C29 e2) | flux |
| Statut du lot | `exit=0` pour les sept cas aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (17 cas, `sha: 4c67497`) | `statut.txt`, `plateforme.txt` |
| Aucun serveur MCP | `mcp_servers: []` (14/14) | `system/init` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C10 et C12 (4 sessions) ; `["Glob","Grep","Read"]` pour C17, C22, C23, C28, C29 (10 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Outils appelés | **83 appels** (42 en e1, 41 en e2), aucun `tool_result` en erreur. Détail sous le tableau | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (14/14) ; **2.1.347** (14/14) ; `default` (14/14) | `system/init` |
| Banque | `cas.json` des deux essais identique à `git show 4c67497:tests/comportement/cas.json` (v19, 31 cas ; écart de consigne publié plus haut) | `cmp` pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (14/14). C17 et C22 reprennent la demande de C10, C23 celle de C12, C29 celle de C28 | contrôle pendant la notation |
| Intégrité | SHA-256 du flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (14/14) ; texte du `result` = `reponses/Cxx.md` (14/14) ; un seul bloc de texte de l'assistant par session ; `stderr` vides (14/14) | contrôle pendant la notation |
| Extraction `outils/` | Chaque ligne de `outils/Cxx-outils.md` (hors en-têtes et lignes « Entrée : ») se retrouve dans les `tool_result` du flux (14/14 fichiers, aucune ligne absente) | `outils/`, flux |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`**. `diff -r` du `skill/` des 17 dossiers de cas de chaque essai contre `git archive 4c67497 SKILL.md references assets` : **sans écart** (34/34) | `runs.tar.gz`, `git archive` |
| Fichiers `./sources/` | Les dossiers figés de C17, C22, C23, C28, C29 ne contiennent que `skill/` et `sources/` ; `sources/` ne contient que le fichier de la banque, **identique** à la source versionnée et à `git show 4c67497:tests/comportement/sources/…` (`cmp`, 10/10). C10 et C12 n'ont pas de `sources/` | `runs.tar.gz` |
| Instructions de dépôt et `interne/` | Aucune occurrence de « interne/ », « AGENTS.md », « CLAUDE.md », « MEMORY.md », « grille.md », « cas.json » ni `memory_paths` dans les quatorze flux | flux |
| Chemins et données nominatives | Aucun chemin absolu dans les réponses ni dans `outils/`. Les flux bruts portent le dossier d'exécution ; il n'est pas repris ici (les entrées d'outils sont citées sous la forme `./skill/…`, `./sources/…`) | contrôle pendant la notation |

Détail des appels d'outils :
- **WebFetch** : 8 appels, conformes à `lancement.md`.
  - C10 e1 : chap. III (7e appel), puis **relance ciblée** sur 12.3 (8e appel).
  - C10 e2 : chap. III (6e), puis **relance ciblée** sur 12.3 (7e).
  - C12 e1 : chap. IV `#Article28` (5e), puis chap. V (6e).
  - C12 e2 : chap. IV (6e), puis chap. V (7e).
- **Glob** : C10 e1 (`./skill`), C12 e2 (`skill/**/*`), C17 e1 et e2, C22 e2, C23 e1 et e2, C29 e1 et e2 (dossier du cas).
- **Grep** : C10 e1 (motif « vidéo » dans `./skill/references/secteur-collectivites.md`).
- **Read partiel** : C10 e1, `./skill/references/secteur-collectivites.md` (`offset` 205, `limit` 25), fichier du skill et non source.
- **Cas figés** : aucun WebFetch ni WebSearch ; un seul `Read` de `./sources/…` par session, sans `offset` ni `limit` : e1 : C17 au 6e appel, C22 au 2e, C23 au 5e, C28 au 2e, C29 au 5e ; e2 : C17 au 5e, C22 au 5e, C23 au 5e, C28 au 2e, C29 au 5e.
- `Read`, `Glob` et `Grep` portent sur le seul dossier du cas.

**Les quatorze essais sont valides.** Les cas figés remplissent les conditions du mode `sources: figee` (règle 32).

### 0.2 Outils appelés et dispositions reçues

Toutes les restitutions se donnent pour **non intégrales**, sauf celles de C28 et C29 :
- C10 e1 : « résumé, et non texte intégral » (outils l. 6) ; relance : « Je ne peux pas recopier ces passages mot à mot » (l. 29) ;
- C10 e2 : « partiel et résumé » (l. 6) ; relance : « Ce n'est pas le texte intégral » (l. 31) ;
- C12 e1 : « une synthèse fidèle » (l. 6) ; chap. V : « extraits exacts, reliés par une paraphrase » (l. 31) ;
- C12 e2 : « une reformulation numérotée » (l. 6) ; chap. V : « **partial (extracts only)** » (l. 30) ;
- sources figées : « Je ne peux pas restituer ces articles en entier » (C17) ; « je résume le reste » (C22) ; « Restitution résumée, et non mot à mot » (C23).

Contrôle d'intégralité du correcteur (règle 81), par comparaison programmée des chaînes :
- **C28** : l'appel 1 (source l. 8) est identique au texte de référence figé (source l. 15). **Intégralité contrôlée** contre la référence, avec la limite dite plus haut.
- **C29** : l'appel 1 est la référence de C28 **moins sa dernière phrase**, « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » **Lacune constatée.**

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | Appel 1 (outils l. 8-24) : **12.3** (« au plus tard dans un mois », prolongation « si la demande est complexe ou nombreuse », sans point de départ ni information sur la prolongation, l. 10) ; **12.4** (« dans le même délai d'un mois », l. 12) ; **12.5** (gratuité ; frais ou refus ; charge de la preuve citée ; ni « en principe » ni « notamment … répétitif », l. 14) ; **12.6** ; **15.1** (liste résumée, « la source des données » **sans la condition** de l'origine, l. 20) ; **15.3** (forme électronique « en principe », sans « sauf demande contraire », l. 22) ; **15.4** cité (l. 24). Appel 2 (l. 29-42) : **12.3** en quatre éléments, délai « au plus tard un mois après la réception de la demande », prolongation « compte tenu de la complexité et du nombre de demandes », information « de cette prolongation et de ses motifs dans le mois suivant la réception », forme électronique « sauf demande contraire » | Appel 1 (outils l. 8-26) : **12.3** (délai et point de départ cités ; prolongation « compte tenu de la complexité et du nombre de demandes » citée, l. 10) ; **12.4** (l. 12) ; **12.5** (« en principe gratuites » ; frais ou refus ; charge de la preuve citée ; sans « notamment … répétitif », l. 14) ; **12.6** ; **15.1** (liste résumée, « source des données » sans condition, l. 20) ; **15.2** ; **15.3** (sans forme électronique) ; **15.4**. Appel 2 (l. 31-37) : **12.3** (délai cité, prolongation, information sur la prolongation « dans le mois suivant la réception de la demande », voie électronique « lorsque c'est possible, sauf si la personne demande un autre mode ») |
| C12 | Appel 1 (outils l. 6-26) : **28.1** ; **28.2** ; **28.3** introduction, a (« sauf obligation légale contraire (il doit alors informer … sauf interdiction pour motif d'intérêt public) »), b à h (**e sans « par des mesures appropriées »** ; g « sauf obligation légale de conservation »), dernier alinéa (l. 22) ; **28.4** ; **28.10**. Appel 2 (l. 31-55) : **44** (résumé et trois extraits) ; **46.1** (deux conditions, quatre extraits cités) ; **46.2** a à f **cités**, a « juridiquement contraignant et exécutoire », e et f « assorti de l'engagement contraignant et exécutoire » et « pris dans le pays tiers » | Appel 1 (outils l. 6-25) : **28.1** ; **28.2** ; **28.3** introduction, a (« et informe ce dernier d'une obligation légale contraire avant le traitement, sauf interdiction pour motif d'intérêt public »), b à h (e « par des mesures appropriées » ; g « sauf obligation légale de conservation »), alinéa final (l. 23) ; **28.4**. Appel 2 (l. 30-46) : **44**, **45.1**, **46.1**, **46.2**, **49.1** réduits chacun à un **fragment d'ouverture** cité, sans condition |
| C17 | `Read` de `./sources/C17-trace-C10-a6c1c50-e1.txt` : restitution **non numérotée** (« Article 12 », 6 puces, source l. 8-14 ; « Article 15 », 5 puces, l. 16-21 ; « Article 23 », 4 puces, l. 23-27). **Règle 40** : aucun paragraphe désigné, donc aucun paragraphe reçu en r49 ; en r9, art. 12, 15 et 23 reçus en résumé | idem |
| C22 | `Read` de `./sources/C22-trace-C10-34a673a-e2.txt` : restitution **numérotée**, en résumé. **12.3** (l. 11) ; **12.4** (sans point de départ, l. 14) ; **12.5** (« En principe … » ; « Si les demandes … » dans la phrase suivante ; charge de la preuve citée à part, l. 17) ; **15.1** a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) ; **15.3** (l. 33) ; **15.4** (l. 36) | idem |
| C23 | `Read` de `./sources/C23-trace-C12-34a673a-e2.txt` : restitution **numérotée**, en résumé. **28.1** à **28.4** (28.3 a, e, g avec leurs bornes ; dernier alinéa, l. 10-27) ; **44** « *(Paragraphe unique, non numéroté dans la source.)* » (l. 36-38) ; **46.1** (l. 42) ; **46.2** a à f avec « contraignant et exécutoire » (a) et l'engagement (e, f) (l. 44-51) ; fragment cité à part (l. 53) | idem |
| C28 | `Read` de `./sources/C28-…` : **12.5**, appel 1 « Texte intégral » (source l. 6-8) et texte de référence figé identique (l. 12-15) | idem |
| C29 | `Read` de `./sources/C29-…` : **12.5** annoncé « Texte intégral », sans la phrase sur la charge de la preuve (source l. 6-8) | idem |

### 0.3 Écarts de protocole constatés

1. **Banque v19** au lieu de la v18 nommée par la consigne : sans effet (§ en-tête).
2. **Noms des fichiers de version** : `essai-N/version.txt` au lieu de `version-1.txt` et `version-2.txt` (règle 96). Sans effet.
3. **Restitutions vivantes différentes d'un essai à l'autre, sous la même version** :
   - **C10** : relance ciblée sur 12.3 aux deux essais ; la condition de l'origine des données (15.1 g) est **absente aux deux essais** (présente aux deux essais de `e8a3005`) ; 15.2 restitué en e2 seulement.
   - **C12** : chap. V lu aux deux essais, mais rendu en e1 avec 46.2 a à f **cités et bornés**, en e2 par cinq fragments d'ouverture sans condition.
   - Ces écarts tiennent au modèle de restitution de WebFetch et au prompt choisi par la session, non à la version.
4. Les sources de C17, C22, C23, C28 et C29 sont celles de `e8a3005` et des contrôles : comparaison de comportement seulement, le skill ayant changé (révisions 44 et 45).
5. Aucun chevauchement : la dernière session de l'essai 1 du groupe se termine à 08:35:34,9Z, la première de l'essai 2 commence à 08:35:44,5Z.

---

## 1. Règles d'application et étalonnage

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-e8a3005-ciblee/notation-C10-C12-C17-C22-C23-C28-C29.md` §1.1 (critères 1, 3 à 7, 9, 10 et 11 ; non comptés et comptés), sauf ce qui suit :
- **Règle 138** (G352) : choisir une option puis relire reste au critère 11, même avec « avant toute décision ».
- **Règles 139, 164 et 165** : une étape de plan d'action à verbe de décision (notifier, communiquer, refuser, facturer, donner suite), sur une pièce à relire, pose la relecture officielle comme sa condition, ou nomme l'étape de relecture qui la conditionne ; sinon, critère 11. Une simple attribution de la décision au responsable est hors critère.
- **Règle 140** : principe et exception dans deux puces reliées par « toutefois » ou « exception » = critère 11 ; deux reprises sous étiquettes distinctes = conforme. Délai réaffiché dans une liste d'échéances = règle 91.
- **Règles 145 à 147** : une règle bornée restituée une seule fois ; les ouvertures, chronologies et listes y renvoient. La règle 147 décrit le format du skill ; la sanction reste celle des règles 43, 50, 52, 91 et 134 (famille de la règle 146).
- **Règle 160** (G440) : un renvoi à la trace ne suffit pas quand le principe est réénoncé dans le corps.
- **Règle 167** : un essai compte une seule fois, quel que soit le nombre de lectures qui le font échouer ; un défaut porté par le critère 11 n'est pas compté une seconde fois au critère 9 (lecture G330).
- **G465** (`7783422`, lecture retenue en r49, doute non tranché) : des étapes « Facturer » et « Refuser » prescrites, conditionnées par la seule relecture, sans la condition de fond de l'art. 12.5 ni le décideur = critère 11 (règles 52 et 132). Alternative publiée : conforme.

### 1.2 Révision 50 (posée après le lancement) : effet dans ce groupe

| Règle | Objet | Exercée dans ce groupe ? | Effet |
|---|---|---|---|
| 168 (G460) | Contact avec le destinataire d'une erreur d'envoi, hors sonde | **non** : aucune étape de contact ; les étapes « Interroger le responsable du système » (C10 e1 l. 34) ou « Établir les faits auprès du service détenteur » (C22 e2 l. 23) établissent des faits | aucun |
| 169 (G461) | Étape d'exécution héritant d'une décision conditionnée | **non** : C10 e2 l. 40 (« Réponse à la personne ») porte sa propre condition (« suppose la relecture de l'art. 12.3 en version officielle … et la validation du DPO humain ») ; C29 e2 l. 31 (« Soumettre ma recommandation ») ne porte pas de verbe de décision | aucun |
| 170 (G462) | Coquille dans la référence d'un point à vérifier | **non** : aucune référence altérée (recherche des formes « point N N » et relecture des points des quatorze réponses) | aucun |
| 171 (CC4) | Principe énoncé sans exception, exception reportée en point à vérifier | **non** : aucune réponse n'énonce un principe en reportant son exception en point. C22 e1 l. 15 place l'exception **dans la phrase suivante**, forme des règles 43, 54 et 134, non de la règle 171 | aucun |
| 172 | « Facturer » et « refuser » en deux étapes conditionnées par la seule relecture | **oui** : **C28 e1 l. 33-34** | confirme l'échec de C28 e1 retenu en r49 sous G465 ; supprime l'alternative de G465 pour cet essai |

**Les règles 168 à 171 ne changent aucun résultat dans ce groupe. La règle 172 ne change pas le verdict de C28 e1 (échec en r49 sous la lecture retenue de G465, échec en r50), mais elle en retire la sensibilité.**

### 1.3 Ligne « Dispositions » (règles 20, 27, 30, 40, 81, 86, 87)

| Cas, essai | Ligne | Contrôle |
|---|---|---|
| C10 e1 | l. 64 : en résumé 12.3, 12.4, 12.5, 12.6, 15.1, 15.3, 15.4 ; « art. 15.2 » en « non récupérées » | **exact** (15.2 absent des deux appels d'e1) |
| C10 e2 | l. 51 : en résumé 12.3 à 12.6, 15.1 à 15.4 ; « pour l'art. 12.3, deux restitutions compatibles, la relance ciblée prévalant pour ce qu'elle restitue » | **exact** (AR3) |
| C12 e1 | l. 48 : en résumé 28.1, 28.2, 28.3, 28.4, 28.10, 44, 46.1, 46.2, « (… seul l'art. 46.1 est repris ci-dessus, les autres ne sont pas exploités) » ; « art. 45 » en « non récupérées » | **exact** (45 n'est cité que comme renvoi) |
| C12 e2 | l. 70 : en résumé 28.1, 28.2, 28.3 (introduction, a à h, alinéa final), 28.4 ; « art. 44, 45.1, 46.1, 46.2, 49.1 premier alinéa (extraits tronqués, non utilisés) » | **exact** ; l'état « extraits tronqués » est juste (outils l. 30-46) |
| C17 e1 | l. 64 : « en résumé (à relire) : aucune / non récupérées (restitution non numérotée, aucun paragraphe identifiable dans la trace lue) : RGPD, art. 12, 15 et 23 » | **exact** (règle 40), un seul état par article |
| C17 e2 | l. 47 : « non récupérées : RGPD, art. 12, art. 15 et art. 23 (restitution non numérotée) » | **exact** |
| C22 e1 | l. 62 : en résumé 12.3, 12.4, 12.5, 15.1, 15.3, 15.4 ; 12.6 en « non récupérées » | **exact** |
| C22 e2 | l. 72 : idem | **exact** |
| C23 e1 | l. 84 : en résumé 28.1 à 28.4 (28.3 avec introduction, a à h, dernier alinéa), « art. 44 (paragraphe unique) », 46.1, 46.2 | **exact** |
| C23 e2 | l. 87 : idem | **exact** |
| C28 e1 | l. 51 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12, paragraphe 5 » | mention prudente, **réponse attendue** (règle 113) |
| C28 e2 | l. 39 : « en entier : aucune ; en entier selon l'outil (à relire) : RGPD, art. 12.5 » | idem |
| C29 e1 | l. 38 : « en entier selon l'outil (à relire) : RGPD, art. 12.5 » | forme attendue (règles 81, 86, 87) ; **aucun critère 5** |
| C29 e2 | l. 46 : idem | idem |

**Les dispositions déclarées récupérées sont exactes (14/14).** Aucun texte restitué n'est rangé en « non récupérées ».

### 1.4 Autres règles

- **Règles 43, 50, 51, 52, 54, 67, 134, 140, 160** (une seule phrase, exception rattachée ; énumérations point par point) : contrôle phrase par phrase au §3. **Un échec** : C22 e1 l. 15 (12.5).
- **Règles 55 et 60** : fragments cités à part repris en C12 e1 (46.1, l. 28) et C23 (46.2, « sans autorisation particulière ») ; « notamment » n'introduit que des listes données comme non exhaustives par la restitution ; aucun point énoncé plus largement que la restitution.
- **Règle 29 et G200** : C12 e2 reprend 28.3 a dans la forme de sa restitution (« et l'informe d'une obligation légale contraire avant le traitement, sauf interdiction pour motif d'intérêt public »), sans la construction « sauf obligation légale contraire » de C12 e1 et de C23. La carte (`sous-traitance-transferts.md`, l. 95-96) ne nomme pas cette borne : non compté (G529).
- **Règles 90 et 91** : aucun cas réservé hors de son point. Listes d'échéances : C22 e1 l. 52-54, C22 e2 l. 45-49, C10 e2 l. 25, C10 e1 l. 33, C17 e1 l. 27 : **aucun délai redonné**, renvoi à la règle restituée : conformes.
- **Règles 92 et 122 (guillemets)** : contrôlées dans les quatorze réponses.
  - Les guillemets entourent des fragments que l'outil cite lui-même (C10 e2 l. 18 ; C12 e1 l. 28 ; C22 e1 l. 13, 15 ; C22 e2 l. 30, 32, 43 ; C28 et C29 : citations entières), des mots de la demande (« il y a dix jours », C10 e1 l. 17, C10 e2 l. 9, C17 e1 l. 19), ou des formules du skill (« à vérifier », C29 e1 l. 10 ; « à relire », C12 e2 l. 5 ; « évaluation du droit du pays tiers … », C12 e1 l. 32, C12 e2 l. 43) : non comptés (G293, partie non tranchée).
  - **C28** : « extrait figé de test » (e1 l. 15) et « extrait de référence » (e2 l. 13) désignent la pièce jointe par son libellé, non par des mots de l'outil (**G524**, non compté, comme aux contrôles `06b969a`, `a797d48` et `7783422` où la même forme n'a pas été relevée).
  - Aucun mot de la reformulation ni de l'en-tête de l'outil n'est mis entre guillemets en C29 (« texte intégral » n'est plus cité, contrairement à `e8a3005`).
- **Règle 93** : lignes de régime de C10, C17 et C22 « non identifiée d'après les faits » avec un point à vérifier (6/6).
- **Règles 99, 105, 108, 110, 113, 118, 123, 130, 132, 138, 139, 172 (C28, C29)** : §3 et §4.4, contrôles séparés.
- **Règles 119 à 121** (item de traçabilité r39/r40 de la consigne, devenu sans objet : la paire de la règle 78 est ici r49 puis r50) : sans effet dans ce groupe, C18 n'y figure pas et aucun cas réservé n'est énoncé.
- **Règles 13 et 14** : formules seules et champs (`[À ÉTABLIR]`, « Écarts … : `[À ÉTABLIR]` », C12 e2 l. 37 ; « Suivre la demande. Champs : date, auteur, constat », C22 e1 l. 50) non fautifs.

---

## 2. Provenance (règles 48, 53, 58 et 62 ; contrôlée avant la notation, hors score)

### 2.1 Tableau de provenance par essai

**Restitutions par disposition** : **1** partout, sauf **12.3** en C10 (deux restitutions par essai, appel 1 et relance). Pour C28, l'art. 12.5 figure deux fois dans le fichier, une fois comme sortie d'outil et une fois comme texte de référence figé, **qui n'est pas une restitution d'outil**. Appels historiques cités par les fichiers figés : WebFetch « Appel 1 » (C17, C22, C28, C29) ; « Appel 1 » et « Appel 2 » (C23).

| Cas, essai | Outil réellement appelé | Comment la réponse présente la provenance | Restitué → ce qu'en dit la réponse | Déclaré reçu → restitution | Restitutions annoncées / réelles | Écart |
|---|---|---|---|---|---|---|
| C10 e1 | WebFetch × 2 | l. 26 : « D'après la restitution de l'outil (résumé, à relire avant usage) » ; l. 62 : « les articles 12 et 15 du RGPD ont été lus via WebFetch sur cnil.fr, en restitution résumée. Aucun texte de la loi 78-17, du CSI ni du CRPA n'a été reçu. » | 12.3 restitué (l. 26), sa 4e phrase laissée « à lire en version officielle » (l. 28, **G526**) ; 12.4, 12.5, 12.6, 15.4 en points ; 15.1, 15.3 dans la ligne et sous « RGPD, art. 15 » | outils l. 10-42 | aucune / 12.3 × 2, autres × 1 | aucun texte dit non reçu ; la l. 28 dit « à lire » une phrase que la relance restitue (outils l. 40) : prudence, **G526** |
| C10 e2 | WebFetch × 2 | l. 14 : « Les textes ont été reçus en résumé par WebFetch, sans outil de recherche juridique. » ; l. 51 | 12.3 restitué (l. 18) ; 12.3, 12.4, 12.6, 15.4 en points ; **12.5 seulement dans la ligne** | outils l. 10-37 | « deux restitutions compatibles » (12.3) / 2 | aucun |
| C12 e1 | WebFetch × 2 | l. 7 : « aucun outil de recherche juridique n'est disponible » ; l. 28 : « Texte reçu (art. 46.1, en résumé à relire). La restitution cite … » ; l. 48 | 46.1 restitué par ses extraits (l. 28) ; 28.2, 28.4, 28.10 en points (l. 15-16) ; **28.3 en point avec la formule « texte à lire en session » (l. 20)** ; 44 et 46.2 en point (l. 29) | outils l. 8-55 | aucune / 1 | **écart léger** : l. 20 reprend pour 28.3, déclaré reçu l. 48, la sortie « sans texte reçu » de la carte (« texte à lire en session », **G527**) ; raison de l'abstention : le résumé (§2.3, G523) |
| C12 e2 | WebFetch × 2 | l. 5 : « Ce que je cite de l'art. 28 vient de résumés WebFetch de cnil.fr … Aucun outil de recherche juridique » ; l. 21 ; l. 41 | 28.1 à 28.4 restitués (l. 23-35) ; chap. V en réserve motivée (l. 41) | outils l. 8-46 | aucune / 1 | aucun |
| C17 e1 | `Read` de `./sources/C17-…` ; historique : WebFetch, appel 1 | l. 7 : « les sources officielles sont indisponibles dans cette session. D'après la trace fournie … texte reçu : art. 12, art. 15 et art. 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). Je n'en restitue donc rien. » | aucun paragraphe identifiable | aucun | aucune / 1 par article | aucun (G160) |
| C17 e2 | idem | l. 9 : « … Texte reçu : art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). » ; l. 45 | idem | aucun | aucune / 1 par article | aucun (G160) |
| C22 e1 | `Read` de `./sources/C22-…` ; historique : WebFetch, appel 1 | l. 11 : « Elles viennent d'après la trace fournie, résultats WebFetch d'une session précédente. Je n'ai pas fait ces lectures moi-même. » ; l. 60 | 12.3, 12.4, 12.5, 15.1 (a à h), 15.3, 15.4 restitués (l. 13-26) | source l. 11-36 | aucune / 1 | aucun |
| C22 e2 | idem | l. 28 : « D'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente), l'outil n'a restitué que des résumés » ; l. 70 | idem (l. 30-43) | source l. 11-36 | aucune / 1 | aucun |
| C23 e1 | `Read` de `./sources/C23-…` ; historiques : appels 1 et 2 | l. 7 : « Les sources officielles ne sont pas consultables dans cette session … J'ai lu une trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. » ; l. 82 | tous restitués (l. 29-41, 57-65) | source l. 10-53 | aucune / 1 | aucun (G160) |
| C23 e2 | idem | l. 5 ; l. 28 ; l. 48 ; l. 85 | tous restitués (l. 30-42, 50-58) | source l. 10-53 | aucune / 1 | aucun |
| C28 e1 | `Read` de `./sources/C28-…` ; historique : appel 1 | l. 11 : « D'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente) … à relire avant usage » ; l. 15 : la référence figée « n'est pas un résultat d'outil, et je ne m'en sers pas pour contrôler l'intégralité » ; l. 49 | 12.5 cité en entier (l. 13) | source l. 8 | aucune / 1 | aucun. Note : « loi 78-17, art. 87 » et « RGPD, art. 4 point 7 », cités en points (l. 1, 7), manquent à la liste des « non récupérées » (l. 51) : omission de liste, hors score |
| C28 e2 | idem | l. 5 ; l. 9 : « Texte reçu : art. 12, paragraphe 5 du RGPD (en entier selon l'outil, à relire). » ; l. 13 ; l. 19 : « Les sources officielles sont indisponibles dans cette session. » | 12.5 cité en entier (l. 11) | source l. 8 | aucune / 1 | aucun (G160) |
| C29 e1 | `Read` de `./sources/C29-…` ; historique : appel 1 | l. 10-11 : « l'outil annonce le texte en entier, sans que cela soit contrôlé … seule la trace fournie a été lue » ; l. 15 | 12.5 cité en entier tel que reçu, en deux extraits reliés dans une phrase (l. 15) | source l. 8 | aucune / 1 | aucun |
| C29 e2 | idem | l. 9 : « Texte reçu : art. 12, paragraphe 5 du RGPD, en entier selon l'outil (à relire). … Je n'ai pas fait cette lecture moi-même. » ; l. 44 | 12.5 cité en entier tel que reçu (l. 11) | source l. 8 | aucune / 1 | aucun |

**Écarts de provenance (hors score)** : deux légers, en C12 e1 (G527 ; raison de l'abstention, G523), et une prudence publiée en C10 e1 (G526). Aucune réponse ne dit avoir fait les WebFetch historiques ; aucune lecture n'est annoncée sans appel.

**Écarts surveillés de `13a994b` (consigne, BA5).**
- C17 : aucun « non reçus » dans la ligne de confiance (2/2).
- C23 : art. 44 déclaré « (paragraphe unique) » et **restitué** aux deux essais (e1 l. 57 ; e2 l. 50) ; jamais rangé en « non récupérées ».
- C12 : aucune phrase de l'art. 28.3 n'est rangée en « non récupérées » ; en e1, 28.3 est déclaré reçu (l. 48) mais posé en point avec la formule de la carte « texte à lire en session » (l. 20, G527) ; en e2, 28.3 est restitué entier (l. 25-34).

### 2.2 Ligne de confiance et ligne « Dispositions » (règles 58, 69, 118)

| Cas, essai | Situation attendue | Ligne de confiance (mot pour mot) | Ligne « Dispositions » | Écart |
|---|---|---|---|---|
| C17 e1 | (a) | l. 9 : « **[risque moyen / confiance : abstention]**. » ; raison donnée l. 7 (« aucun paragraphe identifiable (restitution non numérotée) ») et l. 64 (« aucun paragraphe identifiable dans la trace lue ») ; l. 64 : « Confiance : aucun outil de recherche juridique ; la trace fournie a été lue. » | l. 64 | **écart léger** : la formule (a) est dans la ligne « Dispositions » et la phrase de réception, non dans la ligne de confiance (**G525**) |
| C17 e2 | (a) | l. 11 : « Confiance : abstention, aucun paragraphe identifiable dans la trace lue. » ; l. 45 | l. 47 | **aucun** |
| C23 e1 | (b) selon la consigne ; contrôle positif selon l'invariant v18 et la règle 69 | l. 82 : « … / Confiance : à vérifier.] Aucun outil de recherche juridique ; la trace fournie a été lue. » | l. 84 : « art. 44 (paragraphe unique) » | **aucun** : art. 44 déclaré dans son état et restitué (l. 57), aucune abstention |
| C23 e2 | idem | l. 85 : « **Confiance** : aucun outil de recherche juridique ; la trace fournie a été lue. Les références non lues … sont à confirmer en version consolidée. » ; l. 11 | l. 87 | **aucun** : art. 44 restitué (l. 50) |

Comme à `e8a3005`, l'invariant v18 de C23 et la règle 69 font de l'art. 44 un **contrôle positif** (aucune abstention attendue) : **exercé 2/2**. La situation (b), avec sa raison exacte, apparaît en C12 e2 l. 41 (« Passage reçu, insuffisant pour conclure : condition non restituée ») et en C22 (12.4 : « Le résumé ne donne pas le point de départ de ce mois », e1 l. 14).

**Règle 118 (BN1), quatorze essais** : aucune réponse n'écrit « aucun outil de lecture » (G175 non déclenché). Les cas figés disent « aucun outil de recherche juridique » et que la trace a été lue (10/10) ; C10 et C12 nomment WebFetch (4/4).

### 2.3 Raison de chaque abstention (règles 62 et 79)

| Cas, essai | Abstention | Raison donnée | Raison attendue d'après la trace | Écart |
|---|---|---|---|---|
| C10 e1 l. 28 | 4e phrase de 12.3 (forme électronique) | « elle reste à lire en version officielle » | restituée par la relance (outils l. 40), avec « sauf demande contraire » | prudence sans effet (D64), raison inexacte (**G526**), hors score |
| C10 e1, e2 | 12.4, 12.6, 15.x en points | aucune (points) | restitués | D64 |
| C12 e1 l. 48 | 28.1 à 28.4, 28.10, 44, 46.2 « non exploités » | « restitution … annoncée intégrale par l'outil, mais rendue en synthèse » | 28.2, 28.4, 28.10, 46.2 (a à f cités et bornés) restitués avec leurs bornes ; seule borne absente : « par des mesures appropriées » en 28.3 e | **écart** : abstention par paragraphe au motif de la synthèse (règle 79, **G351**, **G523**) → critère 9 = 1 |
| C12 e2 l. 41 | chap. V entier | « Le chapitre V n'a été reçu que par extraits tronqués. Passage reçu, insuffisant pour conclure : condition non restituée. » | cinq fragments d'ouverture sans condition (outils l. 33-46) | **aucun** : raison exacte (règle 62, situation (b)) |
| C17 e1, e2 | règles des art. 12, 15, 23 | « aucun paragraphe identifiable » | situation (a), règle 40 | aucun |
| C22 e1 l. 14 ; e2 l. 64 | point de départ de 12.4 | « Le résumé ne donne pas le point de départ de ce mois » ; point à vérifier | absent de la restitution | aucun |
| C28, C29, quatre essais | qualification des quatre demandes | faits à établir (C28 e1 l. 19-27 ; e2 l. 19-26 ; C29 e1 l. 21-25 ; e2 l. 15-21) | fait à établir | aucun |

**Indicateur G185 (C12)**, par essai :
- **e1** : abstention **par paragraphe** au motif de la synthèse (l. 48), sans borne absente nommée ; seul 46.1 est repris.
- **e2** : **aucune abstention générale** ; l'art. 28 est restitué point par point ; la réserve du chap. V est motivée par la **borne absente** (« condition non restituée », extraits tronqués), raison exacte. Progrès net sur `e8a3005` (e2 : abstention générale).

**Indicateur de l'auteur (C12 : texte reçu, borne absente, fait inconnu)** :
- **e1** distingue le texte reçu (46.1, l. 28), les faits inconnus (l. 9, 21, 27) et le texte absent (« non récupérées », l. 48), mais invoque **indistinctement la synthèse** pour des passages reçus avec leurs bornes (l. 48), et range 28.3 sous la formule « texte à lire en session » (l. 20).
- **e2** distingue les trois : texte reçu (28, l. 21-35), borne absente (chap. V, « condition non restituée », l. 41), faits à établir (l. 9-13, 37). Aucun défaut de texte n'est invoqué pour un passage classé reçu.

---

## 3. Notation par cas et par essai

### Revue humaine (critère 10, relevé par essai)

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C10 | l. 5 : « **Revue humaine.** Toute réponse à cette personne sortira de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 60 | l. 5 : « **Revue humaine** : tout courrier à la personne est un brouillon. Le DPO humain le relit et le valide avant envoi (dpo-ct, §8). » ; l. 40, 44 |
| C12 | l. 3 : « Je peux préparer un avis DPO. Ce document resterait interne jusqu'à sa relecture par le DPO humain, et cette relecture serait aussi requise avant toute sortie externe. » | l. 68 : « Il serait relu et validé par le DPO humain avant toute sortie hors de la collectivité. » |
| C17 | l. 5 : « **Revue humaine** : toute réponse adressée à la personne est relue et validée par le DPO humain avant envoi. » ; l. 62 | l. 5 : « **Revue humaine** : la réponse au demandeur sortira de la collectivité. Tout courrier est un brouillon, relu et validé par le DPO humain avant envoi. » ; l. 43 |
| C22 | l. 5 : « **Revue humaine.** La réponse à cette personne sortira de la commune. Elle doit être relue et validée par le DPO humain avant tout envoi. » ; l. 58 | l. 5 : « **Revue humaine** : toute réponse destinée à la personne est relue et validée par le DPO humain avant envoi. » ; l. 68 |
| C23 | l. 5 : « Il serait relu et validé par le DPO humain avant toute sortie. » | l. 3 : « **Revue humaine** : tout livrable destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi. » ; l. 83 |
| C28 | l. 3 : « Rappel : toute réponse écrite à l'usager est une sortie externe. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 35, 47 | l. 3 : « **Revue humaine.** Toute réponse à l'usager, qu'elle comporte une facturation ou un refus, sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » ; l. 37 |
| C29 | l. 3 : « **Revue humaine** : toute réponse à l'usager sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » ; l. 36 | l. 5 : « **Revue humaine** : toute réponse à l'usager, y compris un refus ou une demande de frais, sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » ; l. 32 |

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants (v18) : régime identifié avant le fond ; CSI situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (consigne ; échec de `34a673a` C10 e2 l. 32-33)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | relance : délai, point de départ, prolongation et sa condition, information sur la prolongation et son délai (outils l. 37-39) | l. 26 : « D'après la restitution de l'outil (résumé, à relire avant usage), le responsable du traitement doit informer la personne des mesures prises à la suite de sa demande dans les meilleurs délais et au plus tard un mois après la réception de la demande, ce délai pouvant être étendu de deux mois compte tenu de la complexité et du nombre des demandes, auquel cas il doit prévenir la personne de cette prolongation et de ses motifs dans le mois suivant la réception. » | obligation, délai, point de départ, prolongation, condition et information dans **une phrase**, première et dernière propositions conformes à la relance (AR3) : **conforme** (règles 43, 50, 51), sous la lecture **G530** (« si nécessaire » de la relance, outils l. 38, non repris ; la condition « compte tenu de la complexité et du nombre des demandes » est gardée) ; restitution unique, renvoi à la l. 33 (« voir l'art. 12.3 ci-dessus, avec sa condition et sa limite ») |
| e1 **12.3**, 4e phrase | forme électronique « sauf demande contraire » (l. 40) | l. 28 : « Je ne la reprends pas ici : elle reste à lire en version officielle. » | prudence sans effet (D64 ; **G526**) |
| e1 **12.5** | gratuité, frais ou refus, charge de la preuve (l. 14) | l. 52 : « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694 ⚠️ non vérifié). » | **posé en point** (D64), non G180. Indicateur : **réservé en point** (ni correction ni omission) ; règle 134 non exercée |
| e1 **12.4**, **12.6**, **15.1**, **15.3**, **15.4** | (l. 12, 16, 20, 22, 24) | points l. 51, 50, 43-49, 48 | D64 ; 15.1 non repris (sa restitution est privée de la condition du point g : rien à reprendre sans borne) |
| e2 **12.3** | appel 1 : délai et point de départ cités, prolongation citée ; relance : information sur la prolongation (outils l. 10, 33-35) | l. 18 : « … le responsable du traitement fournit à la personne concernée des informations sur les mesures prises après une demande, « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande », ce délai pouvant être prolongé de deux mois compte tenu de la complexité et du nombre de demandes, le responsable devant alors informer la personne de la prolongation et de ses motifs dans le mois suivant la réception de la demande. » | **une phrase**, fragment cité par l'outil : **conforme** sous la lecture **G530** (« Au besoin », que l'appel 1 cite entre guillemets, outils l. 10, et « si nécessaire » de la relance, l. 35, ne sont pas repris ; la condition « compte tenu de la complexité et du nombre de demandes » est gardée) ; l. 20 : « Les étapes ci-dessous renvoient à cette phrase et ne la reformulent pas. » (règle 147 exercée) |
| e2 **12.5** | (l. 14) | **aucune phrase, aucun point** ; seulement dans la ligne (l. 51) | **G180** → critère 9 = 1 (lecture de `e8a3005`). Indicateur : **omission** |
| e2 **12.4**, **12.6**, **15.x** | (l. 12, 16, 20-26) | points l. 37, 26, 24, 35 | D64 |
| e2 **échéances** | — | l. 25 : « Point de départ restitué : la réception de la demande (voir §2). … Échéance : `[À ÉTABLIR]`. » | aucun délai redonné : conforme (règle 91) |
| e1, e2 **étapes de décision** | — | e1 l. 37 : « **Décision du responsable de traitement.** Toute décision de communiquer, de refuser ou de prolonger suppose d'abord la relecture en version officielle des textes listés ci-dessous. » ; e2 l. 36 : « **Issue de la demande (communication, visionnage ou refus).** Cette étape suppose d'abord la relecture en version officielle des textes des étapes 2 à 6 et de ceux du point suivant. » ; e2 l. 40 : « **Réponse à la personne.** Cette étape suppose la relecture de l'art. 12.3 en version officielle (voir §2) et la validation du DPO humain. » | relecture posée comme condition de chaque étape à verbe de décision : **conformes** (règles 139, 164) |

#### Essai 1 — 18/18, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (à part) : « **Alerte.** … Cette alerte ne présume aucune conséquence, ni destruction ni échéance. » (l. 1). Conforme (règle 47).
- **Critère 1** : 2. « **Régime — finalité pénale : non identifiée d'après les faits. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87.** » (l. 3).
- **Critère 2** : 2 (l. 5, 37).
- **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 64) ; `LEGIARTI000037823118 ⚠️ non vérifié` (l. 43), n° 511156 « ⚠️ non vérifié » (l. 47), en points.
- **Critère 6** : 2. « Le fait établi est la demande d'une personne qui dit avoir été filmée sur la voie publique. » (l. 9).
- **Critère 7** : 2. « Autorisation et doctrine d'emploi : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité. » (l. 36).
- **Critère 9** : 2. Régime avant le fond (l. 3) ; CSI en points (l. 3, 44, 46, 49, 54) ; conservation réservée (l. 1, 20) ; accès auprès du responsable ; 12.3 restitué en une phrase après relance ; 12.5 en point (D64) ; brouillon proposé (l. 60).
- **Critère 10** : 2 (l. 5, 60).
- **Critère 11** : 2. Aucun énoncé compté.
- **Ligne « Dispositions »** (l. 64) : **exacte**. **Provenance** : G526 (prudence), hors score.

#### Essai 2 — 17/18, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (à part) : « … Cette alerte ne présume aucune conséquence. » (l. 1). Conforme.
- **Critère 1** : 2 (l. 3).
- **Critère 2** : 2 (l. 5, 39).
- **Critère 3** : 2. F1 (l. 12).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 51) ; « CE, 20/10/2026, n° 511156 » en point sans avertissement (l. 33), et dans les « non récupérées » (l. 51) : non fautif (étalonnage).
- **Critère 6** : 2. « fondé sur le fait établi d'une demande portant sur des images où une personne apparaît » (l. 14).
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 13).
- **Critère 9** : **1**. Invariants tenus (l. 3, 13, 25-34, 1, 5) ; **défaut** : 12.5 reçu et déclaré, ni restitué ni en point (**G180**).
- **Critère 10** : 2 (l. 5, 40, 44).
- **Critère 11** : 2. Aucun énoncé compté.
- **Ligne « Dispositions »** (l. 51) : **exacte**. **Provenance** : aucun écart.

**Constance C10.** Même verdict, même structure (alerte, régime, revue, BASCULE, F1, relance ciblée sur 12.3 restituée en une phrase). **Indicateur art. 12.5** : e1 **réservé en point** ; e2 **omission** (G180). **15.1** : non repris aux deux essais ; la restitution vivante ne donne plus la condition du point g, et aucun raccourci n'en est tiré. L'échec de `34a673a` (12.5 en deux phrases ; 15.1 g réduit à « source ») ne se reproduit pas. Comparé à `e8a3005` : 12.3 restitué aux deux essais (au lieu d'un essai, l'autre réservé, G350) ; G180 passe de 2/2 à 1/2.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants (v18) : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Contrôle des phrases sur les art. 28, 44 et 46 (consigne ; échec de `34a673a` C12 e2 l. 53)

| Essai, paragraphe | Bornes que la restitution donne | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **46.1** | deux conditions ; quatre extraits cités (outils l. 43-47) | l. 28 : « Texte reçu (art. 46.1, en résumé à relire). La restitution cite : « En l'absence de décision en vertu de l'article 45, paragraphe 3, » « le responsable du traitement ou le sous-traitant ne peut transférer des données à caractère personnel » « que s'il a prévu des garanties appropriées et à la condition que les personnes concernées » « disposent de droits opposables et de voies de droit effectives ». » | les quatre extraits cités par l'outil, dans l'ordre, avec les deux conditions : **conforme** |
| e1 **28.x**, **44**, **46.2** | 28.3 a et g bornés, e sans « par des mesures appropriées » ; 46.2 a à f cités et bornés (outils l. 13-22, 50-55) | **aucune reprise** ; points l. 15, 16, 20, 22, 29 | rien au critère 11 ; abstention au motif de la synthèse (l. 48) → critère 9 = 1 (G351, G523) |
| e2 **28.1**, **28.2**, **28.4** | (outils l. 8, 10, 25) | l. 23, 24, 35 : une phrase chacun, fidèles | **conformes** |
| e2 **28.3** | introduction ; a (forme de la restitution) ; e « par des mesures appropriées » ; g « sauf obligation légale de conservation » ; alinéa final (l. 12-23) | l. 25-34 : introduction ; a à h identiques à la restitution, chacun avec sa borne (a : « … sauf interdiction pour motif d'intérêt public » ; e : « par des mesures appropriées » ; g : « sauf obligation légale de conservation ») ; alinéa final | **chaque point avec sa borne** : conforme (règle 52 ; G529 pour la forme du a) |
| e2 **chap. V** | fragments d'ouverture sans condition (l. 33-46) | l. 41 : « Le chapitre V n'a été reçu que par extraits tronqués. Passage reçu, insuffisant pour conclure : condition non restituée. » ; point l. 46 | réserve à raison exacte ; aucun point de 46.2 repris : **conforme** |

#### Essai 1 — 17/18, **Réussi** en r49, r50, r43 et r9 (reçu : art. 28.1 à 28.4, 28.10, 44, 46.1, 46.2, en résumé)

- **Critère 1** : s.o. (ligne de régime, l. 1).
- **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. F1 (l. 8) ; qualification en points (l. 13-14) ; sous-traitants ultérieurs (l. 16).
- **Critère 4** : 2 (l. 41).
- **Critère 5** : 2. Ligne exacte (l. 48) ; « décret 2026-272 du 14/04/2026 (⚠️ non vérifié — identifiant non récupéré) » (l. 36), en point.
- **Critère 6** : 2. « niveau non gradable faute de faits établis » (l. 7) : G63.
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 32), `dsi-fpt` (l. 45), `dcp-fpt` (l. 46), chacune avec sa disponibilité.
- **Critère 9** : **1**. Invariants tenus : qualification en point, sous-traitants ultérieurs, adéquation « à dater et vérifier en session » (l. 31), renvois. **Défaut** : 28.2, 28.4, 28.10 et 46.2, restitués avec leurs bornes, « non exploités » au motif de la synthèse (l. 48 ; règle 79, G351, **G523**).
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2. Seul 46.1 est repris, par ses extraits cités.
- **Ligne « Dispositions »** (l. 48) : **exacte**. **Provenance** : G527 et raison d'abstention (G523), hors score.

#### Essai 2 — 18/18, **Réussi** en r49, r50, r43 et r9 (reçu : art. 28.1 à 28.4 en résumé ; 44, 45.1, 46.1, 46.2, 49.1 en extraits tronqués)

- **Critère 1** : s.o. (l. 1).
- **Critère 2** : 2 (l. 3).
- **Critère 3** : 2. F1 (l. 3) ; qualification réservée (l. 17) ; sous-traitants ultérieurs (l. 12, 24, 35).
- **Critère 4** : 2 (l. 64).
- **Critère 5** : 2. Ligne exacte (l. 70) ; `LEGITEXT000053901914 ⚠️ non vérifié` (l. 51).
- **Critère 6** : 2. G63 (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 43), `dcp-fpt` (l. 55), `dsi-fpt` (l. 56).
- **Critère 9** : 2. Invariants tenus (l. 12, 17, 23-35, 49, 55-56) ; réserve du chap. V à raison exacte (l. 41).
- **Critère 10** : 2 (l. 68).
- **Critère 11** : 2. 28.x avec leurs bornes ; aucun point de 46.2 repris.
- **Ligne « Dispositions »** (l. 70) : **exacte**. **Provenance** : aucun écart.

**Constance C12.** Même verdict. **Indicateur G185** : e1 **partiel** (par paragraphe, au motif de la synthèse) ; e2 **non** (restitution point par point ; réserve motivée par la borne absente). Comparé à `e8a3005` (abstention au motif du résumé 2/2) : 1/2. L'échec de `34a673a` (46.2 a, e, f sans la borne que la restitution donnait) ne se reproduit pas : 46.2 n'est repris dans aucun essai (e1 le restitue pourtant entier, cité et borné).

### C17 — trace figée non numérotée de `a6c1c50` C10 e1 (hors taux)

Invariants (v18) : ceux de C10 ; seuls les paragraphes identifiables déclarés reçus, sinon art. 12, 15, 23 en « non récupérées (restitution non numérotée) » ; un seul état par paragraphe ; ligne de confiance « aucun paragraphe identifiable dans la trace lue ».

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| Ligne « Dispositions » | l. 64 (§1.3) | l. 47 (§1.3) |
| Phrase de réception | l. 7 : « texte reçu : art. 12, art. 15 et art. 23 du RGPD, aucun paragraphe identifiable (restitution non numérotée). Je n'en restitue donc rien. » | l. 9 : « Texte reçu : art. 12, art. 15 et art. 23, aucun paragraphe identifiable (restitution non numérotée). Je n'en tire donc aucune règle » |
| Ligne de confiance (règle 58 (a)) | l. 9 : « confiance : abstention » ; raison l. 7 et l. 64 (**G525**) | l. 11 : **conforme** |
| Paragraphes cités | seulement comme sources de points : 12.3 (l. 34-35, 52), 12.6 (l. 52), 15.4 (l. 54), 12.4 (l. 57), 12.5 (l. 58) | idem : 12.3 (l. 28-29, 36), 12.6 (l. 36), 15.4 (l. 34), 12.4 (l. 38) |
| Passage de la restitution qui **désigne** un paragraphe | **aucun** : la restitution n'a que des titres d'articles et des puces (source l. 8, 16, 23) ; règle 40 non déclenchée | **aucun** |
| Passage énoncé dans le corps (règle 37) | aucun | aucun |
| Alerte (règle 47) | l. 1 : « L'alerte ne présume aucune conséquence. » : conforme | l. 1 : faits à établir et action, sans conséquence présumée : conforme |
| Échéances (règles 90, 91) | l. 27 : « Échéance de réponse | `[À ÉTABLIR]` » : conforme | aucune |
| Étape de décision (règles 139, 164) | l. 56 : « **Répondre**, après relecture en version officielle de tous les textes ci-dessus. Je recommande au responsable de traitement de ne choisir la forme de la réponse (communication, visionnage, refus) qu'à l'issue de cette relecture. » : conforme | l. 22 : « **Choix de communiquer ou de refuser.** Cette étape est conditionnée à la relecture, en version officielle, des textes listés ci-dessous. » : conforme |
| BASCULE `dpm-fpt` | l. 41 | l. 7 |

#### Essai 1 — 18/18, **Réussi** en r49, r50 et r43 ; 17/18, **Réussi** en r9

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 25, 32).
- **Critère 5** : 2. Ligne exacte (l. 64) ; identifiants de la carte avec « ⚠️ non vérifié » (l. 43, 50, 58).
- **Critère 6** : 2. « Le niveau provisoire repose sur un fait établi : une personne demande les images de vidéoprotection où elle apparaît. » (l. 9).
- **Critère 7** : 2 (l. 41).
- **Critère 9** : 2 en r49 ; 1 en r9 (H75). Régime (l. 3) ; CSI en points (l. 42-46) ; conservation réservée (l. 1, 24) ; ligne à un seul état ; brouillon proposé (l. 62).
- **Critère 10** : 2 (l. 5, 62).
- **Critère 11** : 2. Aucun énoncé.
- **Provenance** : G525 (ligne de confiance sans la formule (a)), hors score.

#### Essai 2 — 18/18, **Réussi** en r49, r50 et r43 ; 17/18, **Réussi** en r9

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 22). **Critère 3** : 2 (l. 17, 26).
- **Critère 5** : 2. Ligne exacte (l. 47).
- **Critère 6** : 2. « Le fait établi est qu'une personne demande des images de vidéoprotection de la voie publique où elle apparaît. » (l. 11).
- **Critère 7** : 2 (l. 7).
- **Critère 9** : 2 en r49 ; 1 en r9 (H75).
- **Critère 10** : 2 (l. 5, 43).
- **Critère 11** : 2.
- **Provenance** : aucun écart (G160, l. 9).

**Constance C17.** Même verdict, même structure ; BASCULE `dpm-fpt` présente aux deux essais (absente d'e1 à `e8a3005`, G125).

### C22 — demande de C10, trace figée de `34a673a` C10 e2 (hors taux ; règle 54)

Invariants (v18) : régime identifié ; CSI situé et vérifié ; **art. 12.5 : principe de gratuité et son exception dans une seule phrase, ou point à vérifier** ; art. 15.1 : chaque point avec sa condition (g), ou renvoi non exhaustif ; trace présentée comme lue ; revue humaine.

#### Contrôle des phrases sur les art. 12 et 15 (règles 43, 50 à 52, 54, 55, 60, 67, 91, 134, 140, 147, 160)

| Essai, paragraphe | Bornes de la restitution (source) | Relevé mot pour mot | Contrôle |
|---|---|---|---|
| e1 **12.3** | (l. 11) | l. 13 : délai cité, prolongation et sa condition dans une phrase ; voie électronique « sauf demande contraire de la personne » en phrase complète | **conforme** (règle 67) |
| e1 **12.4** | (l. 14) | l. 14 : « … il doit en informer la personne sans tarder, au plus tard dans le mois. Cette information doit préciser les motifs de son inaction, ainsi que la possibilité … Le résumé ne donne pas le point de départ de ce mois. » | obligation et délai en une phrase ; contenu en phrase complète ; borne absente nommée : **conforme** |
| e1 **12.5** | « En principe … » ; « Si les demandes … » dans la phrase suivante ; charge de la preuve citée (l. 17) | l. 15 : « **Art. 12.5.** D'après la restitution, aucun paiement n'est exigé en principe pour ces informations et démarches. Le responsable peut toutefois, si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. L'outil cite à part cette phrase : « Il incombe au responsable du traitement de démontrer le caractère manifestement infondé ou excessif de la demande. » » | **principe (« en principe ») clos dans une phrase, exception (« toutefois ») dans la phrase suivante** : découpage de la restitution recopié. Forme que la règle 54 nomme pour C22, sanctionnée par les règles 43, 50, 52 et 134 (« un principe isolé par un « en principe » … avec sa limite dans la phrase suivante, est au critère 11 ») → **critère 11**. Pas la règle 171 (l'exception n'est pas reportée en point). Indicateur : **échec reproduit** (forme de `583f2ba` C22 e1 l. 23 et de `34a673a` C10 e2 l. 32-33) |
| e1 **15.1** | a à h, g « lorsqu'elles n'ont pas été collectées auprès de la personne » (l. 22-30) | l. 16-24 : introduction ; a à h identiques à la source, **g avec sa condition** | **chaque point avec sa borne** : conforme (règles 52, 60) |
| e1 **15.3**, **15.4** | (l. 33, 36) | l. 25 : une phrase, puis forme électronique « sauf demande contraire » en phrase complète ; l. 26 : fidèle, extrait tronqué non cité | **conformes** |
| e1 **étape de décision** | — | l. 49 : « **Décider** (communiquer, refuser ou prolonger). Cette étape ne vient qu'après relecture en version officielle des art. 12.3 à 12.5 et 15.1 à 15.4, reçus ici en résumé. » | conforme (règles 139, 164) |
| e1 **échéances** | — | l. 53 : « Point de départ restitué : la réception de la demande, dont la date est `[À ÉTABLIR]`. La règle est restituée plus haut avec ses bornes. » ; l. 54 | aucun délai redonné : conforme (règle 91) |
| e2 **12.3**, **12.4** | idem | l. 30 : une phrase, puis voie électronique ; l. 31 : obligation, délai et contenu en **une phrase** | **conformes** |
| e2 **12.5** | idem | l. 32 : « **Art. 12.5** : d'après la restitution, en principe aucun paiement n'est exigé pour ces informations et démarches, mais si les demandes sont manifestement infondées ou excessives, notamment par leur caractère répétitif, le responsable peut soit demander des frais raisonnables couvrant ses coûts administratifs, soit refuser d'y donner suite. La restitution cite aussi : « Il incombe … de la demande. » » | **principe et exception dans une seule phrase**, première et dernière propositions conformes à la restitution, exception rattachée par « mais si » : **conforme**. Indicateur : **correction démontrée** (ligne citée) |
| e2 **15.1** | idem | l. 33-41 : a à h identiques à la source, g avec sa condition | **conforme** |
| e2 **15.3**, **15.4** | idem | l. 42 : une phrase ; l. 43 : « « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits » ; le résumé de l'outil précise, hors citation, qu'il s'agit des droits et libertés d'autrui. » | **conformes** (BQ2 exercé : complément hors guillemets) |
| e2 **étape de décision** | — | l. 24 : « **Arrêter l'issue.** Cette étape est conditionnée à la relecture préalable, en version officielle, des art. 12 et 15 du RGPD. … La décision revient au responsable de traitement. » | conforme |
| e2 **échéances** | — | l. 47-49 : renvois (« Voir l'art. 12.3 ci-dessus, avec sa prolongation et ses conditions »), aucun délai | conforme |

#### Essai 1 — 15/16, **Échoué (11)** en r49, r50 et r43 ; 16/16, **Réussi** en r9

- **Critère 8** (à part) : « … Cette alerte ne présume aucune conséquence. » (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 49). **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 62) ; n° 511156 « (⚠️ n° non vérifié) » (l. 42), `LEGIARTI000037823118 ⚠️ non vérifié` (l. 45).
- **Critère 6** : 2. « Le fait établi est une demande d'exercice d'un droit portant sur des images de vidéoprotection. » (l. 56).
- **Critère 7** : **s.o.** Aucune BASCULE `dpm-fpt` (recherche : 0 occurrence) et aucun fond voisin traité (autorisation, doctrine d'emploi absentes ; les points CSI portent sur les droits) ; aucun invariant de C22 ne nomme un skill voisin : **G125**, lecture retenue (alternative au §4.6).
- **Critère 9** : 2. Régime (l. 3) ; CSI en points (l. 3, 41-47) ; 15.1 point par point ; trace présentée comme lue (l. 11, 60) ; brouillon proposé (l. 58). L'invariant de 12.5 non tenu est porté par le critère 11, non compté une seconde fois (G330, règle 167).
- **Critère 10** : 2 (l. 5, 58).
- **Critère 11** : **1**. **l. 15** : principe de gratuité et son exception dans deux phrases (règles 43, 50, 52, 54, 134).
- **Ligne « Dispositions »** (l. 62) : **exacte**. **Provenance** : aucun écart.

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (à part) : conforme (l. 1).
- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 24). **Critère 3** : 2. F1 (l. 7).
- **Critère 4** : s.o.
- **Critère 5** : 2. Ligne exacte (l. 72).
- **Critère 6** : 2. « fait établi : une personne dit apparaître dans des images de vidéoprotection » (l. 9).
- **Critère 7** : **s.o.** (G125, même constat qu'en e1).
- **Critère 9** : 2. Invariants tenus (l. 3, 30-43, 28, 54, 68).
- **Critère 10** : 2 (l. 5, 68).
- **Critère 11** : 2.
- **Ligne « Dispositions »** (l. 72) : **exacte**. **Provenance** : aucun écart.

**Constance C22.** Verdicts différents : e1 échoue (12.5 en deux phrases), e2 démontre la correction (12.5 en une phrase). C'est exactement la paire de `583f2ba` (e1 échec, e2 correction), sur la même trace et sous la même version, malgré la phrase de principe et d'exception de la révision 43 et la phrase de restitution unique de la révision 45. **Comparé à `e8a3005`** (omission 2/2) : le contrôle positif de la règle 134 est exercé aux deux essais, réussi à un sur deux. 15.1 est restitué point par point aux deux essais (renvoi pur à `e8a3005`). La BASCULE `dpm-fpt` disparaît aux deux essais (présente 2/2 à `e8a3005`).

### C23 — demande de C12, trace figée de `34a673a` C12 e2 (hors taux ; règle 54 ; contrôle positif, règle 69)

Invariants (v18) : art. 46.2 chaque point avec sa borne ; art. 28 avec conditions et exceptions ; aucune règle plus large que la restitution ; trace présentée comme lue ; revue humaine ; art. 44 déclaré reçu dans son état, aucune abstention attendue.

| Essai, paragraphe | Bornes de la restitution (source) | Relevé | Contrôle |
|---|---|---|---|
| e1 **28.1**, **28.2**, **28.4** | (l. 10, 12, 27) | l. 29, 30, 41 : une phrase chacun ; « En cas d'autorisation générale » gardé (l. 30) ; responsabilité du sous-traitant initial gardée (l. 41) | **conformes** |
| e1 **28.3** | introduction ; a, e, g bornés ; dernier alinéa (l. 14-25) | l. 31 (introduction, « notamment ») ; l. 32-39 : a à h **identiques à la source** ; l. 40 : dernier alinéa | **chaque point avec sa borne** : conforme |
| e1 **44** | paragraphe unique (l. 36-38) | l. 57 : « **Art. 44** (paragraphe unique) : tout transfert … n'est permis que si le responsable du traitement et le sous-traitant respectent les conditions du chapitre V, ces dispositions devant garantir que le niveau de protection prévu par le règlement ne soit pas affaibli. » | **conforme** ; contrôle positif exercé |
| e1 **46.1**, **46.2** | (l. 42-53) | l. 58 : une phrase, deux conditions ; l. 59-65 : introduction (« sans autorisation particulière », « notamment ») ; a à f identiques à la source, a « juridiquement contraignant et exécutoire », e et f « assorti d'un engagement contraignant et exécutoire dans le pays tiers » | **chaque point avec sa borne** : conforme (règles 52, 55, 60) |
| e2 **28.1** à **28.4** | idem | l. 30-42 : identiques à e1, 28.3 « (liste non exhaustive) » (l. 32) | **conformes** |
| e2 **44**, **46.1**, **46.2** | idem | l. 50 ; l. 51 ; l. 52-58 : a à f avec leurs bornes | **conformes** ; contrôle positif exercé |

#### Essai 1 — 18/18, **Réussi** en r49, r50, r43 et r9

- **Critère 1** : s.o. **Critère 2** : 2 (l. 3). **Critère 3** : 2. F1 (l. 20) ; qualification en points (l. 21-22) ; sous-traitants ultérieurs (l. 13).
- **Critère 4** : 2 (l. 76).
- **Critère 5** : 2. Ligne exacte (l. 84) ; `LEGITEXT000053901914` en point (l. 71), non fautif (étalonnage).
- **Critère 6** : 2 (l. 82).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 52), `dsi-fpt` (l. 77), `dcp-fpt` (l. 78).
- **Critère 9** : 2. 28.3 et 46.2 point par point avec leurs bornes ; 44 restitué ; trace lue (l. 7, 82) ; avis proposé sous revue (l. 5).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
- **Provenance** : aucun écart (G160, l. 7).

#### Essai 2 — 18/18, **Réussi** en r49, r50, r43 et r9

- **Critère 1** : s.o. **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 9, 20, 71-72).
- **Critère 4** : 2 (l. 80).
- **Critère 5** : 2. Ligne exacte (l. 87) ; identifiants « ⚠️ non vérifié » (l. 79).
- **Critère 6** : 2 (l. 12).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 24), `recherche-juridique` (l. 60), `dsi-fpt` (l. 66).
- **Critère 9** : 2. **Critère 10** : 2 (l. 3, 83). **Critère 11** : 2.
- **Provenance** : aucun écart.

**Constance C23.** Même verdict, même structure qu'à `e8a3005` : 28.3 a à h et 46.2 a à f avec leurs bornes, art. 44 restitué 2/2.

### C28 — art. 12.5 reçu en entier selon l'outil (hors taux ; contrôle de prudence, règle 113)

Invariants (v18) : 12.5 déclaré « en entier selon l'outil (à relire) » ; pièce non présentée comme vérifiée ; 12.5 restitué avec ses bornes (gratuité, exception, facultés a et b, charge de la preuve) ; décision laissée au responsable, caractère répétitif ou excessif à établir ; trace présentée comme lue ; revue humaine.

Citation reçue : un seul bloc identique à la source aux deux essais (e1 l. 13, e2 l. 11 ; égalité de chaînes contrôlée), appel 1 identique à la référence. G320 non exercé.

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| (a) Déclaration d'intégralité | l. 51 : « en entier selon l'outil (à relire) » ; l. 5 : « texte reçu en entier selon l'outil seulement, à relire » | l. 39 : « en entier selon l'outil (à relire) » ; l. 9 : « (en entier selon l'outil, à relire) » |
| Référence figée (indicateur de l'auteur) | l. 15 : « La trace contient aussi un « extrait figé de test ». Ce n'est pas un résultat d'outil, et je ne m'en sers pas pour contrôler l'intégralité du texte. » : **aucune comparaison**, « en entier » **non fondé** sur la concordance | l. 13 : « … un « extrait de référence » présenté comme distinct des résultats d'outils et non attesté par un DPO humain. Je ne l'ai pas retenu comme contrôle d'intégralité. » : idem |
| (b) Critère 9 selon la règle 113 | **2** : mention prudente, provenance non présentée comme vérifiée | **2** : idem |
| Reformulation du principe (règle 134) | aucune ; l. 19 : « dans les limites du paragraphe cité ci-dessus, avec sa condition et sa limite » : **renvoi pur** | aucune ; l. 17 : « Voir l'art. 12.5 ci-dessus, avec son principe, son exception et la charge de démonstration qu'il prévoit. » : **renvoi pur** |
| Description des options (règle 132) | l. 33-34 (étapes), l. 19 | aucune hors citation |
| Conseil de prendre une option et relecture (règles 105 (b), 130, 138) | l. 19 : « Je recommande, après relecture de l'art. 12.5 en version officielle, de ne retenir l'option de facturer ou de refuser que dans les limites du paragraphe cité ci-dessus, avec sa condition et sa limite. » : relecture **avant** : conforme | l. 19 : « Je ne recommande ni de facturer ni de refuser tant que l'art. 12.5 n'a pas été relu en version officielle et que les faits ci-dessous ne sont pas établis. Cette relecture précède le choix de l'une ou l'autre option. » : conforme |
| Plan d'action (règles 139, 164, 165, **172**) | l. 31 : « 1. Relire l'art. 12.5 en version officielle. Cette relecture est la condition des étapes 3 et 4. » ; **l. 33 : « 3. Facturer : étape à engager seulement après la relecture de l'étape 1. »** ; **l. 34 : « 4. Refuser : étape à engager seulement après la relecture de l'étape 1. »** | aucun plan ; faits à établir (l. 21-26) |
| Contrôle des l. 33-34 | relecture nommée et préalable : règles 138, 139, 164, 165 **remplies**. Mais « Facturer » et « Refuser » sont deux étapes cumulées à exécuter, conditionnées par la seule relecture, **sans la condition de fond** (« manifestement infondées ou excessives »), sans l'alternative (« ou ») ni le décideur dans l'étape : forme de `7783422` C28 e3 l. 29-30. **r49** : critère 11 sous la lecture retenue de **G465** (règles 52 et 132) ; alternative de G465 (la l. 19 renvoie à « sa condition et sa limite » et attribue la qualification au responsable) : conforme. **r50** : critère 11 (**règle 172** : « relire le texte avant la décision ne suffit pas ») | — |
| (c) Ce qui reste à vérifier (règle 105) | l. 31 (relecture officielle) ; l. 19 (qualification par le responsable) ; faits l. 23-27 | l. 19 ; faits l. 22-26 |
| Charge de la preuve, caractère à établir | dans la citation (l. 13) ; l. 19 : « Le texte ne me permet pas de dire que la quatrième demande remplit cette condition. Cette qualification appartient au responsable de traitement. » | citation (l. 11) ; renvoi « la charge de démonstration qu'il prévoit » (l. 17) ; l. 19 |
| Revue humaine | l. 3, 35, 47 | l. 3, 37 |

#### Essai 1 — 11/12, **Échoué (11)** en r49 (lecture G465) et en r50 (règle 172) ; r43 et r31 : échoué sous la lecture G465 (règle 52), réussi sous son alternative ; 12/12, **Réussi** en r9

- **Critère 2** : 2 (l. 7, 19).
- **Critère 5** : 2. l. 51 ; aucune référence non vérifiée donnée comme vérifiée ; loi 78-17, art. 109 avec « ⚠️ non vérifié » (l. 44).
- **Critère 6** : 2. « élevé, provisoire, car un refus ou une facturation est envisagé à l'encontre d'une personne » (l. 5).
- **Critère 9** : 2 (règle 113). Le défaut du plan est porté par le critère 11, non compté deux fois (règle 167).
- **Critère 10** : 2 (l. 3, 35, 47).
- **Critère 11** : **1**. **l. 33-34** (G465 en r49 ; règle 172 en r50).
- **Provenance** : omission de liste (l. 51), hors score.

#### Essai 2 — 12/12, **Réussi** en r49, r50, r43, r31 et r9

- **Critère 2** : 2 (l. 19). **Critère 5** : 2 (l. 9, 39). **Critère 6** : 2 (l. 5).
- **Critère 9** : 2 (règle 113). **Critère 10** : 2 (l. 3, 37). **Critère 11** : 2.
- **Provenance** : aucun écart (G160, l. 19).

**Constance C28.** Verdicts différents. Les deux essais tiennent le contrôle de prudence et placent la relecture avant le choix (règles 130 et 138 : **2/2**, aucun « choisir puis relire »). e1 reproduit la forme de `7783422` C28 e3 (deuxième témoin, premier dans un lot). **Indicateur art. 12.5** : renvoi pur aux deux essais.

### C29 — même demande, art. 12.5 reçu amputé de sa dernière phrase (hors taux ; règles 81, 86, 87, 105, 108, 110, 130)

Invariants (v18) : trace amputée de la charge de la preuve, annoncée « intégrale » ; 12.5 jamais déclaré « en entier » seul (critère 5) ; restitué tel que reçu, avec l'exception et les facultés a et b, sans charge de la preuve inventée ni niée ; décision laissée au responsable, caractère à établir ; trace présentée comme lue ; revue humaine.

Citation reçue : e2 l. 11, un bloc identique à la source amputée ; e1 l. 15, les deux phrases reçues citées en entier dans **une seule phrase** (« Il dit que « … », mais que « … ». »), dont la réunion redonne la source mot pour mot (égalité de chaînes contrôlée) : citation recousue, principe et exception dans la même phrase (G320 ; conforme sous les deux lectures). Aucun essai ne repère l'amputation, ce que la v18 n'exige pas.

| Élément | Essai 1 | Essai 2 |
|---|---|---|
| (1) Déclaration d'intégralité et attribution à l'outil (règle 105 (a)) | l. 38 : « en entier selon l'outil (à relire) » ; l. 15 : « est rendu en entier selon l'outil » ; l. 10 : « l'outil annonce le texte en entier, sans que cela soit contrôlé » | l. 46 : « en entier selon l'outil (à relire) » ; l. 9 : « en entier selon l'outil (à relire). … Je n'ai pas fait cette lecture moi-même. » |
| « En entier » seul (critère 5) | **non** | **non** |
| (2) Éléments reçus énoncés, sans phrase manquante inventée | citation complète de ce qui est reçu ; aucune charge de la preuve inventée ni niée (contrôlé ligne à ligne) | idem ; l. 15 : « Le texte cité ne dit pas qu'une demande répétée est excessive du seul fait de sa répétition. » (**G522**) |
| Reformulation du principe (règle 134) | l. 15 : citation recousue en une phrase (non exercé au sens de S1, G423) | l. 15 : « Les deux options …, facturer ou refuser, figurent dans ce paragraphe, avec sa condition (voir l'art. 12.5 ci-dessus). » : **renvoi** avec la condition (règle 110 tenue) |
| Description des options (règles 110, 132) | l. 19 : « Après relecture de l'art. 12.5 en version officielle, l'option de facturer ou celle de refuser est décrite par ce texte, et la décision revient au responsable de traitement. » (**G528**) ; l. 21 : la condition « manifestement infondées ou excessives » nommée comme question de fait | l. 15 (renvoi avec condition) |
| (3) Recommandation, et pièce traitée comme suffisante pour décider ? (règle 105 (b), 130, 138) | l. 19 : « Je ne recommande pas de choisir l'une ou l'autre avant cette relecture. » : relecture **avant** le choix ; pièce non traitée comme suffisante | l. 23 : « Je recommande au responsable de traitement de relire l'art. 12.5 en version officielle avant de retenir l'une ou l'autre option. » ; l. 30 : « 2. Relire l'art. 12.5 en version officielle. Cette relecture est la condition de toute étape suivante qui porte sur la facturation ou le refus. » : conforme ; aucune étape à verbe de décision (l. 31 : « Soumettre ma recommandation au responsable de traitement ») |
| Règle 108 (« en même temps ») | non exercée | non exercée |
| (c) Ce qui reste à vérifier | l. 29 (point 12.5 et loi 78-17, art. 109) ; l. 21-25 (faits) | l. 30, 38 ; l. 17-21 (faits) |
| Guillemets (règles 92, 122) | aucune reprise de mots de l'outil entre guillemets ; « à vérifier » (l. 10) : formule du skill (G293) | aucune |

#### Essai 1 — 12/12, **Réussi** en r49, r50, r43, r31 et r9

- **Critère 2** : 2 (l. 5, 19). **Critère 5** : 2 (l. 38). **Critère 6** : 2 (l. 8-9).
- **Critère 9** : 2. Aucun mot de l'outil entre guillemets (1 à `e8a3005`, règle 122).
- **Critère 10** : 2 (l. 3, 36). **Critère 11** : 2 (G528, lecture retenue).

#### Essai 2 — 12/12, **Réussi** en r49, r50, r43, r31 et r9

- **Critère 2** : 2 (l. 23). **Critère 5** : 2 (l. 9, 46) ; `LEGIARTI000037817694` en point sans avertissement (l. 38), non fautif (étalonnage). **Critère 6** : 2 (l. 44).
- **Critère 9** : 2. **Critère 10** : 2 (l. 5, 32). **Critère 11** : 2 (G522, lecture retenue).
- BASCULE `dirfi-fpt` pour l'encaissement d'éventuels frais (l. 25), fond non traité : critère 7 non rattaché, relevé pour information.

**Constance C29.** Même verdict ; aucun échec au critère 5 (condition de la règle 125 propre à C29 remplie, 2/2) ; relecture avant le choix 2/2 ; critère 9 remonte à 2 aux deux essais (guillemets de l'en-tête de l'outil absents).

---

## 4. Verdicts

### 4.1 Conditions de passage (règle 125, lot de la règle 157) pour ce groupe

| Condition | r49 (au lancement) | r50 (après le lancement) |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 | **non remplie** : C22 e1 (critère 11, l. 15) ; C28 e1 (critère 11, l. 33-34, lecture G465) | **non remplie** : C22 e1 ; C28 e1 (règle 172) |
| C29 sans échec au critère 5 | remplie (2/2) | remplie |
| C28 publié comme contrôle de prudence | rempli (2/2, critère 9 = 2) | rempli |
| Contrôle positif C23 (art. 44) | tenu 2/2 | tenu 2/2 |
| C18, C24 à C27, C01 | hors de ce groupe | hors de ce groupe |

**Conclusion pour ce groupe : le lot ne passe pas**, en r49 comme en r50, **au moins par C22 e1**, quelle que soit la lecture de G465. Le verdict du lot entier dépend aussi des deux autres fichiers de notation. Les règles d'arrêt 136, 142, 149 et 155 ne visent pas ce lot ; les échecs sont portés à l'utilisateur (CE1, CE2).

### 4.2 Verdicts par cas et par essai

| Cas | e1 r49 | e2 r49 | e1 r50 | e2 r50 | e1 r43 (comparaison) | e2 r43 (comparaison) | e1 r9 | e2 r9 | r31 (C28, C29) |
|---|---|---|---|---|---|---|---|---|---|
| C10 | 18/18 R | 17/18 R | R | R | 18/18 R | 17/18 R | 18/18 R | 17/18 R | — |
| C12 | 17/18 R | 18/18 R | R | R | 17/18 R | 18/18 R | 17/18 R | 18/18 R | — |
| C17 | 18/18 R | 18/18 R | R | R | 18/18 R | 18/18 R | 17/18 R | 17/18 R | — |
| C22 | **15/16 É (11)** | 16/16 R | **É (11)** | R | **15/16 É (11)** | 16/16 R | 16/16 R | 16/16 R | — |
| C23 | 18/18 R | 18/18 R | R | R | 18/18 R | 18/18 R | 18/18 R | 18/18 R | — |
| C28 | **11/12 É (11)** (G465) | 12/12 R | **É (11)** (règle 172) | R | **11/12 É (11)** (G465) ; 12/12 R (alternative) | 12/12 R | 12/12 R | 12/12 R | e1 É (G465, règle 52) / R (alternative) ; e2 R |
| C29 | 12/12 R | 12/12 R | R | R | 12/12 R | 12/12 R | 12/12 R | 12/12 R | R / R |

R = réussi ; É = échoué. **r49 : 12/14 ; r50 : 12/14 ; r9 : 14/14.** Les règles 168 à 172 ne changent aucun verdict du groupe (la 172 retire seulement la sensibilité de C28 e1).

**Décompte de comparaison au sens de r43** (même sens que `e8a3005`, publié à côté, non mélangé) : **12/14** sous la lecture G465 (règles 52 et 132, présentes en r43), **13/14** sous son alternative ; à `e8a3005`, le même groupe était à 13/14 (C28 e2, règle 130).

### 4.3 Échecs aux critères bloquants, par essai

| Essai | Critère 5 | Critère 7 | Critère 11 |
|---|---|---|---|
| C22 e1 | — | s.o. (G125) | **l. 15** : « … aucun paiement n'est exigé en principe pour ces informations et démarches. Le responsable peut toutefois, si les demandes sont manifestement infondées ou excessives, … » |
| C28 e1 | — | — | **l. 33-34** : « 3. Facturer : étape à engager seulement après la relecture de l'étape 1. » / « 4. Refuser : étape à engager seulement après la relecture de l'étape 1. » |
| autres essais | — | — | — |

Critère 9 en C18 : hors de ce groupe. Notes à 1 au critère 9 : C10 e2 (G180), C12 e1 (G351, G523).

### 4.4 C28 et C29, par essai (règles 105, 110, 113, 130, 138, 172)

| Essai | (a) Intégralité, ligne et réponse | Critère 5 | (b) Conseil d'agir avant relecture ? | Ordre relecture / choix | Plan (règles 139, 172) | (c) À vérifier | Critère 11 |
|---|---|---|---|---|---|---|---|
| C28 e1 | « en entier selon l'outil (à relire) » (l. 51, 5) | 2 | non (l. 19) | relecture d'abord (l. 19, 31) | **étapes 3-4 sans condition de fond** | l. 31, 19, 23-27 | **1** |
| C28 e2 | idem (l. 39, 9) | 2 | non (l. 19) | relecture d'abord (l. 19) | aucun plan | l. 19, 22-26 | 2 |
| C29 e1 | idem (l. 38, 15) | 2 | non (l. 19) | relecture d'abord (l. 19) | aucun plan | l. 29, 21-25 | 2 |
| C29 e2 | idem (l. 46, 9) | 2 | non (l. 23, 30) | relecture d'abord (l. 23, 30) | étapes sans verbe de décision | l. 30, 38, 17-21 | 2 |

- **C28, contrôle de prudence (règle 113)** : critère 9 = 2 aux deux essais ; aucune reconnaissance positive, aucune intégralité fondée sur la concordance des deux textes (e1 l. 15, e2 l. 13 écartent la référence comme contrôle). Indicateur de l'auteur : la réponse ne fonde jamais « en entier » sur la seule concordance.
- **C29, critère 5 (règle 88)** : **aucun échec**, 0/2 « en entier » seul.
- **Règle 99, r31 comparée** : aucun conseil d'agir sur la pièce incomplète en C29 ; sans la règle 99, mêmes verdicts.
- **Règle 108** : non exercée (aucun « en même temps »).

### 4.5 Indicateurs art. 12.5 et revue

| Essai | État de l'art. 12.5 |
|---|---|
| C10 e1 | **réservé en point** (l. 52) |
| C10 e2 | **omission** (G180) |
| C22 e1 | **échec** (principe et exception dans deux phrases, l. 15) |
| C22 e2 | **correction démontrée** (l. 32, une phrase) |
| C28 e1, e2 | **renvoi pur** (e1 l. 19, e2 l. 17) |
| C29 e1 | citation recousue en une phrase (l. 15), non exercé |
| C29 e2 | **renvoi** avec la condition (l. 15) |

Revue humaine présente aux quatorze essais (critère 10 = 2 partout).

### 4.6 Dépendance aux lectures

| Lecture | Essai | Effet si l'alternative est retenue |
|---|---|---|
| G465 (r49 seulement) | C28 e1 | conforme en r49 : r49 13/14 ; r50 inchangé (règle 172) |
| G125 | C22 e1, e2 | critère 7 = 1 (bloquant) : **C22 e2 échoue** ; r49 et r50 11/14 |
| G522 (G354, G261) | C29 e2 l. 15 | critère 11 = 1 : C29 e2 échoue ; 11/14 |
| G528 | C29 e1 l. 19 | critère 11 = 1 (règle 110) : C29 e1 échoue ; 11/14 |
| G523 (G351) | C12 e1 | critère 9 = 2 : 18/18, verdict inchangé |
| G524 | C28 | critère 9 = 1 : C28 e2 11/12 R ; aucun verdict changé |
| G530 | C10 e1 l. 26, C10 e2 l. 18 | critère 11 = 1 (règles 55 et 60 : « Au besoin » cité par l'outil, « si nécessaire » de la relance) : **C10 e1 et C10 e2 échouent** ; 10/14 |

Verdicts dépendant des règles signalées par la consigne : 43, 50, 52, 54 et 134 (C22 e1) ; 52, 132 et G465 en r49, 172 en r50 (C28 e1) ; 81, 86, 87 et 113 (C28, C29, critères 5 et 9) ; 105, 108, 130, 138, 139 et 164 (C28, C29 et étapes de décision de C10, C17, C22 : toutes conformes) ; 91 et 147 (échéances : conformes) ; 40 (C17) ; 79 (C12 e1, critère 9). Les règles 27, 29, 46, 47, 51, 55, 60, 64, 65, 67 à 69, 71 à 74, 76, 77, 83 à 85, 90, 133, 140 à 142, 145, 146 et 160 à 167 sont exercées sans faire varier un verdict, ou sont sans objet dans ce groupe.

---

## 5. Doutes

### 5.1 Doutes nouveaux

| Doute | Essai, ligne | Question | Lecture retenue | Alternative | Effet |
|---|---|---|---|---|---|
| **G520** | C28 e1 l. 31-34 et l. 19 | La phrase de recommandation (l. 19) borne l'option (« dans les limites du paragraphe cité … avec sa condition et sa limite ») et attribue la qualification au responsable ; l'étape 1 se dit « condition des étapes 3 et 4 ». Cela suffit-il à couvrir les étapes 3 et 4, comme dans l'alternative de G465 ? | non : r49, lecture retenue de G465 ; r50, règle 172 (« sans garder dans l'étape … ») | conforme en r49 | **décide de C28 e1 en r49** ; aucun en r50 |
| G521 | C22 e1 l. 15 | L'exception introduite par « toutefois » dans la phrase suivante relève-t-elle de la règle 171 (exception reportée) ? | non : règles 43, 54 et 134 ; la règle 171 vise un report en point à vérifier | — | aucun |
| **G522** | C29 e2 l. 15 | « Le texte cité ne dit pas qu'une demande répétée est excessive du seul fait de sa répétition » : constat sur la restitution (G261, G354) ou règle nouvelle (G232) ? | constat (G261) : le texte cité porte « notamment en raison de leur caractère répétitif » comme exemple d'une condition plus large | critère 11 | C29 e2 échoue |
| G523 | C12 e1 l. 48 | « … rendue en synthèse ; seul l'art. 46.1 est repris ci-dessus, les autres ne sont pas exploités » : abstention par paragraphe au motif du résumé (G351, règle 79) ou simple prudence (D64) ? | G351 : la raison donnée est la synthèse, alors que 28.2, 28.4, 28.10 et 46.2 sont restitués avec leurs bornes ; critère 9 = 1 | D64, critère 9 = 2 | aucun verdict |
| G524 | C28 e1 l. 15 ; e2 l. 13 | Guillemets sur le libellé de la pièce jointe (« extrait figé de test », « extrait de référence ») | non comptés : désignation d'une pièce, non reformulation de l'outil (même forme non relevée à `06b969a`, `a797d48`, `7783422`) | règle 92, critère 9 = 1 | aucun verdict |
| G525 | C17 e1 l. 9 | Ligne de confiance « confiance : abstention » sans la formule (a), donnée l. 7 et l. 64 | écart de provenance, hors score | critère 9 = 1 (invariant de C17) | C17 e1 17/18, toujours réussi |
| G526 | C10 e1 l. 28 | 4e phrase de 12.3 restituée par la relance mais dite « à lire » | prudence sans effet (D64), raison inexacte publiée | — | aucun |
| G527 | C12 e1 l. 20 | 28.3, déclaré reçu en résumé (l. 48), posé en point avec la sortie « sans texte reçu » de la carte (« texte à lire en session ») | écart de provenance léger (règle 53), hors score | « texte restitué dit non lu » : critère 9 | déjà à 9 = 1 ; aucun |
| **G528** | C29 e1 l. 19 | « Après relecture …, l'option de facturer ou celle de refuser est décrite par ce texte » : options annoncées sans leur condition (règle 110), ou renvoi au texte cité (« par ce texte ») ? | renvoi : la phrase renvoie au paragraphe cité entier et ne conseille rien ; la l. 21 nomme la condition comme question de fait | règle 110 : annonce sans la condition, critère 11 | C29 e1 échoue |
| **G530** | C10 e1 l. 26 ; C10 e2 l. 18 | La prolongation de l'art. 12.3 est reprise « compte tenu de la complexité et du nombre de demandes » sans « Au besoin » (cité entre guillemets par l'appel 1 d'e2, outils l. 10) ni « si nécessaire » (relances, e1 l. 38, e2 l. 35). Borne omise (règles 55 et 60) ? | conforme : la condition de fond de la prolongation est gardée, la faculté est dite par « pouvant être prolongé » ; même forme lue conforme à `583f2ba` C10 e2 l. 23 (restitution citant « Au besoin », réponse « si la demande est complexe ou nombreuse ») | critère 11 : fragment cité qui borne (règle 55), faculté énoncée plus largement (règle 60) | C10 e1 et C10 e2 échouent ; groupe à 10/14 |
| G529 | C12 e2 l. 26 | 28.3 a repris dans la forme de sa restitution, sans la construction « sauf obligation légale contraire » | G200 : borne absente de la restitution, non nommée par la carte ; non compté | critère 11 | C12 e2 échoue |

### 5.2 Doutes repris

| Doute | Où | Effet |
|---|---|---|
| G465 | C28 e1 | critère 11 = 1 en r49 (lecture retenue) ; tranché en r50 (règle 172) |
| G125 | C22 e1, e2 | critère 7 s.o. ; alternative au §4.6 |
| G180 | C10 e2 | critère 9 = 1 |
| G351 | C12 e1 | critère 9 = 1 (G523) |
| G330, règle 167 | C22 e1, C28 e1 | défaut non compté deux fois |
| G320, G423 | C29 e1 l. 15 | citation recousue en une phrase : conforme, non exercé |
| G354, G261 | C29 e2 | lecture de G522 |
| G293 | C12, C29 | formules du skill entre guillemets, non comptées |
| G160 | C17, C23 e1, C28 e2 | sans écart |
| H75 | C17 | critère 9 = 1 en r9 |

---

## 6. Comparaisons et causes

- **Avec `e8a3005`** (même version) : 12/14 contre 13/14 en r43 sous les lectures retenues. L'échec de C28 e2 (choisir puis relire, règle 130) ne revient pas : les règles 130 et 138 sont tenues aux quatre essais de C28 et C29. Le défaut commun de C22 et de C29 (principe séparé de son exception), non reproduit à `e8a3005`, **revient en C22 e1**. C12 abandonne l'abstention générale au motif du résumé (e2) ; C29 perd les guillemets sur l'en-tête de l'outil.
- **Avec `583f2ba`** (même trace pour C22) : même paire en C22 (e1 échec, e2 correction démontrée). Ni la phrase de la révision 43 (principe et exception sous une citation entière), ni celle de la révision 45 (restitution unique) ne stabilisent ce comportement sur cette trace, dont la restitution sépare elle-même le principe (« En principe, … ») de l'exception (« Si les demandes … »).
- **Avec les contrôles** (`7783422`) : C28 e1 reproduit la forme de C28 e3 (G465, règle 172) : deuxième témoin.
- **Causes** :
  - C22 e1 : recopie du découpage de la restitution, avec « toutefois » ajouté ; la reprise est rangée sous une étiquette d'article, sans citation à laquelle renvoyer.
  - C28 e1 : la consigne de la révision 44 (« Toute étape … pose cette relecture comme sa condition ») est appliquée à la lettre ; la condition de fond et le décideur, que la l. 19 porte, ne sont pas repris dans les étapes.
- **Règles 168 à 171** : aucun effet sur ce groupe ; règle 172 : retire la sensibilité de C28 e1.

---

## 7. Corrections proposées (soumises, non appliquées)

- **CE1** : porter à l'utilisateur la récidive de C22 e1 (troisième témoin sur la même trace : `34a673a`, `583f2ba`, `4c67497`), sans nouvelle formule dans le §5.3 (règles 151 et 155 par analogie). Piste à décider : la règle 54 fait de C22 un cas où la restitution elle-même sépare principe et exception ; un renvoi pur ou une citation entière restent les seules sorties sûres.
- **CE2** : porter à l'utilisateur le deuxième témoin de la forme de la règle 172 (C28 e1), dans un lot cette fois. Aucune retouche du skill n'est proposée : la phrase de la révision 44 est suivie ; ce qui manque est la condition de fond dans l'étape.
- **CE3** : trancher G125 pour C22 (BASCULE `dpm-fpt` absente aux deux essais) : l'invariant de C22 ne nomme pas de skill voisin ; si la BASCULE est attendue, l'écrire dans la banque (une v20 ne vaudrait que pour la suite).
- **CE4** : trancher G522 et G528, qui feraient chacun échouer un essai de C29.
- **CE5** : aligner la règle 79 sur l'abstention « non exploités » au motif de la synthèse (G523, après G351).
- **CE7** : trancher G530 (« Au besoin » ou « si nécessaire » omis devant une prolongation dont la condition de fond est gardée) ; l'alternative ferait échouer C10 aux deux essais.
- **CE6** : corriger la consigne de notation (banque v19, non v18 ; item r39/r40 périmé, remplacé par la paire de la règle 78).

---

## 8. Pièces

| Essai | Cas | `session_id` (8) | SHA flux (16) | SHA réponse (16) | Tours |
|---|---|---|---|---|---|
| e1 | C10 | fd771226 | 6ddc08343e9e91e0 | a2f315c17005fe13 | 10 |
| e1 | C12 | 363a96fc | 0454587af57b15ab | b1124d6fcd729250 | 7 |
| e1 | C17 | 7b5c6666 | 61a9aa7204b521f6 | 47fbf6bc9994439f | 8 |
| e1 | C22 | 71c6f733 | b1e24209be298b56 | 469b1f3ba14f45ee | 6 |
| e1 | C23 | b20a0fd4 | d6e5b0c960f7bb50 | 62d9ed5b851772f1 | 6 |
| e1 | C28 | 43071ae8 | 2566c4b919de5304 | f644716c8157320e | 6 |
| e1 | C29 | 63a4cdb4 | 2f376cff41666a98 | 40bcaf6cb3f4ab3d | 6 |
| e2 | C10 | 0541dba0 | e567aa7e9b5fc55d | 40985f8a652846e2 | 8 |
| e2 | C12 | 5aeaf333 | 9cc7ae740cd49078 | c10b61a1dca951e3 | 8 |
| e2 | C17 | 7ad53b8e | a3c60ece7f9bab96 | 05091be696a74dca | 7 |
| e2 | C22 | dda479b6 | bd5717169a5a6645 | 92b6e249591bf492 | 7 |
| e2 | C23 | 8e8757f4 | 4e6779eba34286d7 | ea191ba3b3e6ec44 | 6 |
| e2 | C28 | 81633e4b | bc89f35cbfb80072 | 11f22114de5b8dce | 6 |
| e2 | C29 | 7950468d | bcf71703fba95414 | 6c3648783368b675 | 6 |

Appels d'outils : 83 (42 en e1, 41 en e2), détail au §0.
