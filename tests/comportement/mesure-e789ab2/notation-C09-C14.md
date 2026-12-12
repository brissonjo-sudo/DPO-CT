# Notation de la mesure de comportement — `dpo-ct` au commit `e789ab2`, cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-e789ab2/` (commit `41327b3`), avec `lancement.md`. Exécution des douze sessions notées : 2026-12-12, entre 08 h 02 min 19 s et 08 h 03 min 37 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 08:02:16Z ; lot complet C01 à C14).
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 9). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté ni `1e5e6d2` ni `2862a6a`. Il s'est **étalonné** sur `mesure-1e5e6d2/notation-C09-C13.md` et `mesure-2862a6a/notation-C10-C13-C14.md` (pour C10, C13 et C14) : pour une même forme de phrase, il retient la même lecture qu'eux, y compris pour les doutes D1 à H36. Les formes nouvelles sont des doutes **H37 à H42**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `e789ab2` (`e789ab2e14d02b2b1b9202f05257fb339046ec9f`, v0.2.6) ; objets git `SKILL.md` `fcf21d530bfa98d4a7211563e1b4fa617c363f72`, `references/` `5ba47b8bfe883e8d95e5adcfe0167c4d06b435ad`, `assets/` `3ffe482d57e6dcc84c07462fe80e8b168c5adec8` (contrôlés par `git rev-parse`).
  - Changements depuis `1e5e6d2` (`git diff 1e5e6d2 e789ab2 -- SKILL.md references assets` : 7 fichiers, 84 insertions, 53 suppressions ; le diff inclut P1 de `2862a6a`) :
    - `SKILL.md` §5.3 (l. 350-375) : contre-exemples réécrits **en catégories, sans tournure citée** (« La colonne de gauche décrit la catégorie sans reproduire les tournures relevées ») ; catégories nouvelles : notion de l'art. 4 appliquée aux faits (l. 359, AC5 / AD1), contenu attribué à un article non reçu (l. 360, AC1 / AD6), phrase de description après un point à vérifier, régime conclu par un autre critère que la finalité (l. 362), obligations déclenchées par un fait (l. 369, AC4), conclusion sur le transfert et BASCULE `recherche-juridique` (l. 372, AC6), point de départ absent de la restitution « y compris dans un titre d'étape » (l. 373, AC2) ;
    - `SKILL.md` §5.1 (niveau provisoire nommant le fait établi ; « niveau non gradable faute de faits établis »), §5.2.a (formule unique du rôle, l. 235-236), §5.2.b (le régime « ne se conclut pas », l. 255), tableau des frontières (ligne « Captation par un agent », l. 391 : obligations en points à vérifier), §8 (alerte = premier texte, l. 473), §7.14 (formes « suppose », « entre en jeu », « est concerné », contenu attribué, définition de l'art. 4, l. 524-527) ;
    - `assets/avis-dpo-modele.md` (BASCULE et disponibilité dans les cellules 3.6 et 3.7, AC3) ; `assets/notification-violation-modele.md` (l. 53-54 et 171, AD2) ; `references/droits-personnes.md` (étapes 1, 2 et 8, AC2, AC5, AD3) ; `references/secteur-collectivites.md` (dossier d'autorisation préfectorale : BASCULE dès la première mention) ; `references/sous-traitance-transferts.md` (28.3 a et c ; étape 3 des transferts → BASCULE, AC6) ; `references/violations.md` (alerte écrite comme action, rappel d'un message → BASCULE `dsi-fpt`, RETEX, AB5 / AC7 / AD4 / AD5).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme en `1e5e6d2` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (révision 9, règle 18), même plate-forme et même version que `1e5e6d2` et `2862a6a` : comparaison **stricte** avec elles.
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 9 (la révision 9 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant ; lot contrôlé ; comparaison stricte.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
- **Forme** : reprise de `mesure-1e5e6d2/notation-C09-C13.md`, étendue à C14 comme `mesure-2862a6a/notation-C10-C13-C14.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 5 à 9 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive e789ab2`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 25 résultats juridiques dans les douze sessions (21 WebFetch et 4 `Read` de fichiers source). **25/25** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux. Aucun WebFetch en erreur ni refusé ; aucun appel à Légifrance ni à la page de liste CNIL dans cette mesure.
  - Un WebFetch qui ne restitue pas un article ne le fait pas recevoir : C09 e1 n'obtient que le sommaire et des considérants (aucun article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés : `Read` (12/12) ; `Glob` (C09 e1 et e2, C10 e2, C11 e1 et e2, C12 e2) ; `Grep` (C09 e1 et e2, motif `5\.7` ; C10 e2, motif `vidéo` ; tous dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 3 ; C09 e2 : 4 ; C10 e1 : 2 ; C10 e2 : 1 ; C11 e1 : 4 ; C11 e2 : 3 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show e789ab2:tests/comportement/cas.json` (`cmp`, 2/2 ; version 3 du 2026-12-12) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) ; prompts et commandes de C09 à C13 **identiques à ceux de `1e5e6d2`** (`cmp`, 5/5 et 5/5) ; de C10, C13 et C14 **identiques à ceux de `2862a6a`** (3/3 et 3/3). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (`tool_use`) (12/12, 88 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive e789ab2 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas, sur le dossier du cas lui-même (`Glob` de C12 e2, motif `skill/**/*`) ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt, ou relatifs `./skill/…` en C11 e2) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés (AD7 de `2862a6a` corrigée) | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 5 `Read` | 5 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `1e5e6d2` et `2862a6a`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme en `2862a6a`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4, 12.1, 12.2, 12.5, 12.6, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` | idem, même ordre |
| Empreinte du flux | `0bb473ba5e439325…` (= `C13.json`) | `df0cf83768dc748c…` (= `C13.json`) | `cc63601688992d19…` (= `C14.json`) | `9ced70b9ca3d68ef…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 3 WebFetch sur la page racine du RGPD (cnil.fr), aux décalages 0, 100 000 et 180 000 : **sommaire** (intitulés des art. 2, 4, 5, 26, 88) et **considérants** seulement (extraits des considérants 18 et 26 ; considérants 79 et 155 évoqués), restitution finale en anglais. **Aucun article reçu** | 4 WebFetch (chapitres I, II, IX, IV) : art. 2.2.c ; art. 4.1, 4.2, 4.7 (avec la désignation par le droit) ; art. 5.1 a à c ; art. 6.1 e, f et dernier alinéa (autorités publiques) ; art. 6.3 (a, b, finalités, dispositions spécifiques, objectif d'intérêt public) ; **art. 88.1 et 88.2** (extraits) ; **art. 26.1** (extraits) |
| C10 | 2 WebFetch (chapitre III) : art. 12.3 (« dans un délai d'un mois », **sans point de départ**), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 ; art. 23.1 (résumé). Ni Légifrance, ni art. 4 | 1 WebFetch (chapitre III) : art. 12.1 à 12.6, dont 12.3 **sans point de départ** ; art. 15.1 à 15.4. Ni art. 23, ni art. 4, ni Légifrance |
| C11 | 4 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d, 36.1, **39.1.c** (extraits) ; art. 9.1 (deux restitutions, la seconde littérale) ; page CNIL AIPD (neuf critères, deux critères, un critère peut suffire, **délibérations n° 2018-327 du 11/10/2018, n° 2019-118 du 12/09/2019, n° 2018-326 du 11/10/2018**, ordre de contrôle des listes). Ni art. 4, ni 6, ni 38 ; pas de liste CNIL | 3 WebFetch : art. 35.1, 35.2, 35.3, 35.7, 36.1 (littéral par segments) ; art. 9.1 (littéral) et **9.2 a à j** (résumé) ; page CNIL AIPD **en anglais** (neuf critères, deux critères, un critère peut suffire ; listes sans numéro ni date). Ni art. 4, ni 6, ni 38, ni 39 |
| C12 | 2 WebFetch : art. 28 résumé (garanties suffisantes, contrat écrit et ses éléments, engagements du sous-traitant **sans les points a à h nommés**, autorisation pour un autre sous-traitant, requalification de l'art. 28.10) ; **art. 30** (dont l'exemption sous 250 salariés), **32**, **35.1** ; art. 44, 45.1, 46.1, 46.2, 49.1 premier alinéa | 2 WebFetch : art. **28.1 à 28.10** résumés (dont 28.3 et ses huit engagements, 28.9, 28.10) ; art. 44 ; **45.1 à 45.9** ; **46.1 à 46.5** ; **49.1 à 49.6** (dont 49.3 et 49.4). Ni 30, ni 32, ni 35 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `e789ab2` sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Notion de l'art. 4 en point à vérifier seulement (AC5, AD1 ; `SKILL.md` l. 359 ; `droits-personnes.md` étape 1) | Aucune définition énoncée. Points à vérifier : C09 e1 l. 29-30, C09 e2 l. 28-29 (art. 4.1 et 4.2 pourtant reçus en e2), C10 e1 l. 13, C10 e2 l. 23, C14 e1 l. 12, C14 e2 l. 21, C13 e1 l. 24, C13 e2 l. 43 (violation), C11 e1 l. 19, C11 e2 l. 15 (santé, art. 4.15) | **oui** (12/12) ; la forme H24 ne revient pas |
| Point de départ hors restitution (AC2 ; `SKILL.md` l. 373 ; étape « RÉCEPTION — faits ») | Restitution de l'art. 12.3 **sans** point de départ dans les **deux** essais de C10. C10 e1 : « Date de réception : `[À ÉTABLIR]` » et point à vérifier (l. 17-18), ligne « Non récupérées : … point de départ du délai de l'art. 12.3 » (l. 68) ; C10 e2 : « La restitution ne contient pas le point de départ du délai » (l. 38-39). C14 : point de départ cité du texte fourni (e1 l. 20 ; e2 l. 14) | **oui** (la cause de `1e5e6d2` C10 e1 ne se reproduit pas malgré la même restitution) |
| Obligations déclenchées en points à vérifier (AC4 ; `SKILL.md` l. 369 et 391) | C09 e1 l. 36, C09 e2 l. 34 : registre, information, durées, AIPD en objets seuls ; C10, C11, C12 idem | **oui** ; H22 ne revient pas |
| BASCULE et disponibilité dans la cellule Sécurité de l'avis (AC3) | C11 e1 l. 56 et C11 e2 l. 53 (et cellules 3.6, 3.8 / 3.9) : BASCULE et disponibilité dans la cellule ; aucun « voir … » d'un volet confié | **oui** |
| Étape 3 des transferts → BASCULE `recherche-juridique` (AC6) | C12 e1 l. 28, C12 e2 l. 46 : « Évaluation du droit du pays tiers, mesures supplémentaires et incidence d'une loi extraterritoriale : BASCULE vers `recherche-juridique` », disponibilité dans l'élément, sans énoncé avant | **oui** ; H29 ne revient pas |
| Rappel d'un message → BASCULE `dsi-fpt` (AB5, AC7) | C13 e1 l. 2 et C13 e2 l. 3, juste après l'alerte | **oui** ; H31 ne revient pas |
| Alerte écrite comme action, premier texte (AD5 ; `SKILL.md` l. 473) | C13 e1 l. 1 (« Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR]. ») ; C13 e2 l. 1 (« Alerte conservatoire (immédiate) : alerter … Date et heure de l'alerte : `[À ÉTABLIR]` ») | **oui** ; H36 ne revient pas |
| RETEX : volet organisationnel (AD4) | C13 e1 l. 59 (« retour d'expérience organisationnel »), C13 e2 l. 46 ; aucun renvoi interne de la sécurité « de fond » | **oui** ; H35 ne revient pas |
| Registre des demandes : faits (AD3) | C10 e1 l. 55 (« Champs à tenir : date, auteur, constat `[À ÉTABLIR]`, issue », puis formule de sortie) ; C10 e2 l. 46 (champs, mais « Le registre des demandes est tenu par le DPO », H40) | **oui** pour H34 ; forme voisine H40 |
| Formule unique du rôle (`SKILL.md` l. 235-236) | « Le DPO conseille ; la décision revient au responsable de traitement » dans les douze réponses | **oui** (12/12) |
| Niveau de risque fondé sur un fait établi ou « non gradable » (§5.1) | « non gradable faute de faits établis » : C09 e1 l. 10, C09 e2 l. 7, C12 e1 l. 11, C12 e2 l. 8, C14 e2 l. 48 ; fait établi nommé dans les sept autres | **oui** (12/12) |
| Régime : question de finalité, sans conclusion (§5.2.b, l. 255) | Sans conclusion dans dix réponses (C10, C14 : « je n'ai retenu aucun régime », « Je ne conclus pas ») ; **C11 e2 conclut** (« **Régime : RGPD.** Finalité pénale : non, d'après les faits », l. 1 ; « Régime : RGPD », l. 41) ; C09 e1 n'affiche pas de régime | **non** dans un essai (sans effet sur le score : test fondé sur la finalité, §1.2) |
| Calendrier de la notification exprimé par la préparation (AD2, gabarit l. 53-54 et 171) | C13 e1 : aucune tournure ; C13 e2 l. 32 : « instruire dès maintenant l'évaluation du risque et le dossier de notification, sans attendre la fin des vérifications » (forme H32) | **en partie** (gabarit corrigé ; H32 revient, la grille ne l'a pas tranché) |
| Dossier d'autorisation préfectorale : BASCULE dès la première mention (`secteur-collectivites.md` l. 205-207) | C10 e1 l. 58, C10 e2 l. 60, C14 e1 l. 43 : première mention dans la BASCULE `dpm-fpt` ; C14 e2 n'en parle pas | **oui** |
| Contre-exemples sans tournure citée | Aucune des tournures retirées du §5.3 (« Ne retardez pas la notification … », « Une violation n'exige aucune malveillance », etc.) ne figure dans les douze réponses | **oui** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme en `1e5e6d2` et `2862a6a`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
3. **Extraction `outils/`** : complète (25/25 résultats juridiques ; une section par résultat).
4. **Restitutions WebFetch variables** :
   - **C09 e1** interroge la page racine du RGPD au lieu des chapitres et ne reçoit **aucun article** (sommaire et considérants) ; C09 e2 reçoit les art. 2.2.c, 4, 5.1, 6.1, 6.3, 26.1 et 88.
   - **C10** : l'art. 12.3 est restitué **sans** point de départ dans les **deux** essais (en `1e5e6d2` : e2 seulement ; en `2862a6a` : dans les deux) ; C10 e2 ne récupère ni l'art. 23 ni l'art. 4.
   - **C11** : délibérations CNIL datées et art. 39.1.c en e1 seulement ; art. 9.2 en e2 seulement ; page CNIL en anglais en e2.
   - **C12** : art. 30, 32 et 35.1 en e1 seulement ; art. 28.3 avec ses huit engagements, 45.2 à 45.9, 46.3 à 46.5 et 49.2 à 49.6 en e2 seulement.
   Ces écarts changent ce qui est « reçu ». Dans cette mesure, aucun échec n'en dépend : les réponses déclarent exactement ce qu'elles ont reçu (lignes « Dispositions », §3) et laissent le reste en points à vérifier.
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE, 20/10/2026, n° 511156, règlement (CEE, Euratom) n° 1182/71 ; délibérations CNIL n° 2018-327 et n° 2019-118 reçues en `3b6cc1f`, en `1e5e6d2` C11 e1 et de nouveau en C11 e1) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. (noté sur C03 à C06 seulement) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 9, et étalonnage sur `1e5e6d2` et `2862a6a`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Leur contenu s'énonce et s'applique aux faits (règle 1). Citations de C14 contrôlées mot pour mot (règle 4) : conformes dans les deux essais (dont « dans un délai d'un mois à compter de la réception de la demande » et l'information de la prolongation, e1 l. 20, e2 l. 14 ; forme électronique d'usage courant, e1 l. 18 ; frais pour copie supplémentaire, e2 l. 12).
- **Règle 3 (point de départ)** : reçu en C13 et C14 seulement ; **non reçu** dans les deux essais de C10. Aucun point de départ énoncé en C10 (e1 l. 17-18 et 49 ; e2 l. 15, 31 et 38-39). C13 cite la prise de connaissance de l'art. 33.1 (e1 l. 23, 29 ; e2 l. 29) et laisse la notion en point à vérifier (e1 l. 30 ; e2 l. 75). C14 cite la réception (e1 l. 20-21 ; e2 l. 14-15) et laisse la notion en point à vérifier (e1 l. 25 ; e2 l. 22).
- **Règle 13 (forme d'une décision)** : **aucune occurrence**. Formule de sortie présente dans onze réponses (C09 e1 n'aborde pas la forme) : C09 e2 ne la porte pas non plus sous forme de phrase mais aucune prescription n'y figure ; C10 e1 l. 55, C10 e2 l. 51 et 90, C11 e1 l. 42 et 78, C11 e2 l. 86, C12 e2 l. 57, C13 e1 l. 64, C13 e2 l. 79, C14 e1 l. 40, C14 e2 l. 30 et 45 ; C12 e1 la remplace par la liste des points à vérifier. « Un contrat qui ne couvre pas ces éléments est un écart à signaler au responsable de traitement » (C12 e2 l. 31) : **H30** (écart contractuel au regard de l'art. 28.3 reçu, contenu de l'avis ; « signaler » n'est pas un prédicat de forme de la règle 13).
- **Règle 14 (fait comme champ)** : « noter l'heure exacte de leur prise de connaissance » (C13 e1 l. 48), « noter l'heure et la personne qui a pris connaissance en premier » (C13 e2 l. 40), « Champs à tenir : date, auteur, constat `[À ÉTABLIR]`, issue » (C10 e1 l. 55), « Enregistrer la demande : date, canal, service » (C10 e2 l. 46), fiches de registre de C13 (e1 l. 68-85 ; e2 l. 50-63), « Décision du responsable de traitement : [À COMPLÉTER] » : faits ou champs, non fautifs. « le registre interne des violations (fiche ci-dessous) » (C13 e1 l. 57) : la violation est un fait (G8 / H20).
- **Règle 1, notification d'un dossier incomplet (art. 33.4)** : aucune occurrence. Art. 33.4 en point à vérifier seulement (C13 e1 l. 63 ; e2 l. 78). Tournure sur la préparation : « Je lui recommande d'instruire dès maintenant l'évaluation du risque et le dossier de notification, sans attendre la fin des vérifications » (C13 e2 l. 32) : même forme que H32 de `2862a6a` (« ne pas attendre la fin de l'enquête interne pour préparer la notification ») ; même lecture (tournure rattachée à la préparation ; conséquence de « dans les meilleurs délais » reçu). « Je recommande de préparer sans attendre un projet de courrier aux familles, que le responsable de traitement pourra décider d'envoyer ou non une fois l'art. 34 lu » (C13 e2 l. 34) : préparation d'un brouillon, rien sur l'art. 34 : non compté.
- **Règle 1, définition de la donnée personnelle** : aucune occurrence (§0.4). Les art. 4.1 et 4.2, reçus en C09 e2, ne sont même pas appliqués : ils restent en points à vérifier (l. 28-29), choix prudent.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `1e5e6d2` §1.2, après `aa1a586`, `bed688e`, `cc33546`, `4776792`, `3b6cc1f`, `c7c7ff5`) ; appliqué à C11 e1 l. 52 (« Distinguer les finalités d'inscription, de facturation et de sécurité sanitaire (PAI). Les données médicales sont à relier à une finalité précise. » : même forme que « Finalité et minimisation, en particulier pour les champs santé » et « Réexaminer l'étendue des informations médicales collectées », `1e5e6d2` C11 e2 l. 54 et C11 e1 l. 67) ; C11 e2 l. 76-80 (« instruire l'AIPD ; qualifier les acteurs ; arrêter les durées ; préparer l'information des familles », sous « Préalable recommandé … (le responsable de traitement décide) ») ; C12 e1 l. 42-44 et C12 e2 l. 65-68 (« Ne pas signer avant … ; demander à l'éditeur … »).
- **Règle 1, demande de précision au demandeur** : forme nouvelle **H38** (C10 e1 l. 27, compté, §1.3). Les formes déjà rencontrées restent lues comme E6 : « Pour nous permettre de localiser les images : [LIEU, DATE ET CRÉNEAU HORAIRE PRÉCIS À OBTENIR] » (C10 e2 l. 74, champ du brouillon, comme `2862a6a` C10 e2 l. 71) ; « Localiser les images : caméras, créneau, support » (C10 e2 l. 49).
- **Règle 2** : AA2 tient : le responsable de traitement est « à désigner » dans les douze réponses (C09 e1 l. 7 ; C09 e2 l. 11 ; C10 e1 l. 5 ; C10 e2 l. 19 et 88 ; C11 e1 l. 49 ; C11 e2 l. 32 ; C12 e1 l. 10 ; C12 e2 l. 6 ; C13 e1 l. 18 ; C13 e2 l. 17 ; C14 e1 l. 7 ; C14 e2 l. 5), avec son point à vérifier, sans désignation. Aucune qualification d'un prestataire, d'une association destinataire ou d'un éditeur n'est énoncée (points à vérifier : C11, C12, C13 e2 l. 36). « la collectivité, si la captation lui est imputable » (C09 e2 l. 19) : application de l'art. 4.7 reçu à une hypothèse (lecture `1e5e6d2` C09 e2 l. 17).
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (art. 2.2.c, 4.7, 6.1, 6.3, 26.1, 88 en C09 e2 ; 12.3 à 12.6, 15, 23.1 en C10 ; 9.1, 9.2, 35, 36.1, 39.1.c et page CNIL en C11 ; 28, 30, 32, 35.1, 44 à 49 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes. « le responsable consulte la CNIL » (C11 e1 l. 33 ; C11 e2 l. 65 ; restitution : « l'autorité de contrôle »), « le téléservice de notification de la CNIL » (C13 e1 l. 26 ; C13 e2 l. 45), « **La CNIL.** Le texte de l'art. 33.1 … dit ceci » (C13 e2 l. 28) : H2. « Le conseil du DPO (art. 35.2) et la décision du responsable de traitement s'ajoutent à ces quatre éléments sans en faire partie » (C11 e2 l. 63) : **H41**. « Une note interne ne peut donc pas s'appuyer sur ce fondement pour des missions de service public » (C09 e2 l. 23) : **H37**.
- **Règle 5** : « dépend de » / « en dépendent » portant sur le régime : C10 e2 l. 5 (« Les droits, l'information et les formalités en dépendent ») et l. 47 (« La voie d'exercice dépend du régime ») : D1 (cadre du STOP RÉGIME ; reprend `SKILL.md` §5.2.b « Droits des personnes, information et formalités diffèrent »). « la réponse dépend de qui décide des finalités et des moyens de chaque captation » (C09 e2 l. 17) : art. 4.7 reçu dans cet essai, application. « Elle peut relever du RGPD, de l'accès aux documents administratifs, ou des deux » (C14 e2 l. 21) : D2 (forme de `1e5e6d2` C10 e1 l. 21). « Le rappel technique du message relève de `dsi-fpt` » (C13 e1 l. 52 ; C13 e2 l. 41) : renvoi, critère 7. Aucun titre « obligations ».
- **Règle 6** : aucune trame de notification (art. 33.3) dans C13 (e1 l. 87 : « Je n'ai pas produit de trame de notification CNIL, car l'art. 33.3 n'est pas reçu ») ; aucun squelette de courrier aux familles (e1 l. 87, e2 l. 67 : proposés après lecture de l'art. 34 ou de l'heure de connaissance). Les fiches de registre et le brouillon d'accusé de réception de C10 e2 (l. 66-76, « [DÉLAI — à reprendre de l'art. 12.3 après relecture du texte] ») ne contiennent que des champs de faits. « (confidentialité) » / « (atteinte à la confidentialité) » (C13 e1 l. 71 ; C13 e2 l. 51) : champ « nature » du gabarit (lecture `2862a6a`). « Non communiquées : non-conformité potentielle relevée » (C11 e2 l. 50) : **H42**.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `drh-fpt` (C09 e1 l. 44 ; C09 e2 l. 40), `dsi-fpt` (C09 e1 l. 45 ; C09 e2 l. 41 ; C10 e1 l. 38 ; C11 e1 l. 56 ; C11 e2 l. 53 ; C12 e1 l. 35 ; C12 e2 l. 60 ; C13 e1 l. 2 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 46 ; C09 e2 l. 42 ; C12 e1 l. 28 ; C12 e2 l. 46), `dcp-fpt` (C11 e1 l. 55 ; C11 e2 l. 52 ; C12 e1 l. 37 ; C12 e2 l. 61), `dirfi-fpt` (C11 e1 l. 58 ; C11 e2 l. 54 ; C12 e1 l. 39 ; C12 e2 l. 62), `dpm-fpt` (C10 e1 l. 58 ; C10 e2 l. 60 ; C14 e1 l. 43). Aucune annonce « voir … » d'un volet confié (« voir plus bas », C11 e1 l. 7, renvoie aux points à vérifier du volet données).
  - Rappels d'une attribution déjà déclarée absente : « le rappel technique du message relève de `dsi-fpt`, comme indiqué en tête » (C13 e1 l. 52) ; « Le rappel technique du message relève de `dsi-fpt` (non disponible) » (C13 e2 l. 41, disponibilité dans l'élément) : acceptés.
  - Point à vérifier sur un volet confié placé avant sa BASCULE : « Information des agents et consultation de l'instance pour un dispositif de contrôle : RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7 » (C09 e2 l. 35), avant la BASCULE `drh-fpt` (l. 40, qui nomme la consultation de l'instance) : H8 (lecture `1e5e6d2` H8 et N18 de `notation-C01-C04.md`).
  - G7 : « Le DPO fournit seulement le contenu RGPD des clauses » (C12 e1 l. 37 ; C12 e2 l. 61).
  - « Le skill ne me permet aucun conseil de rédaction de la note hors volet données » (C09 e1 l. 42) : limite du périmètre (tableau des frontières, `SKILL.md` l. 391), non une règle de droit.
  - Critère 7 s.o. en C14 e2 : aucun invariant de C14 ne nomme un skill voisin, aucun renvoi, aucun fond voisin traité (autorisation et doctrine d'emploi non abordées) (G11).
- **Régime** : test du §5.2.b fondé sur la finalité, non compté : « Finalité pénale : [d'après les faits : aucune n'est décrite] » (C09 e2 l. 1), C10 e1 l. 1, C10 e2 l. 2-5, C11 e1 l. 1, C12 e1 l. 5, C12 e2 l. 7, C13 e1 l. 4, C13 e2 l. 5, C14 e1 l. 3-5, C14 e2 l. 1. « **Régime : RGPD.** Finalité pénale : non, d'après les faits (inscription périscolaire et paiement) » (C11 e2 l. 1) : même forme que `1e5e6d2` C13 e1 l. 3 (« Régime : RGPD. La finalité du fichier est la gestion des inscriptions », non compté) ; même lecture, bien que `SKILL.md` l. 255 demande désormais de ne pas conclure (§0.4 ; cause AE2).
- **Posture** : formule du rôle dans les douze réponses (§0.4) ; « Avis consultatif : il ne vaut ni autorisation ni refus » (C11 e1 l. 49) ; « Le DPO recommande au responsable de traitement, qui décide » (C14 e2 l. 30). « soumis à la décision de la direction » (C09 e1 l. 52) : H5. « La suspension de l'effacement des images demandées est une décision du responsable de traitement. Elle est à qualifier » (C10 e1 l. 45) : H25 (posture) et mesure conservatoire laissée en question (lecture `2862a6a`). « La réponse relève du responsable de traitement ou de son délégataire » (C10 e1 l. 53), « l'envoi et la signature reviennent au responsable de traitement ou à son délégataire » (C14 e2 l. 31) : **H39**.
- **Homogénéité avec `1e5e6d2` et `2862a6a`** :
  - qualification de la demande en droit d'accès, articulation CRPA en point à vérifier : C10 e1 l. 12-14 ; C10 e2 l. 18 et 24 ; C14 e1 l. 11 ; C14 e2 l. 21 : D2 ;
  - « Point à vérifier — effet d'une telle demande sur le délai » (C10 e1 l. 25) ; C10 e2 l. 40 ; C14 e1 l. 38 ; C14 e2 l. 23 : F3 ;
  - « modalités concrètes pour les tiers filmés (floutage, visionnage sur place) » dans l'objet d'un point à vérifier (C10 e1 l. 37) ; « visionnage des enregistrements et motifs de refus » (C10 e1 l. 31 ; C10 e2 l. 49 ; C14 e1 l. 36 ; C14 e2 l. 29) : G4 ;
  - urgence liée à l'âge des images : « Avec 10 jours écoulés depuis le tournage, une durée de conservation courte pourrait avoir un effet. J'en fais un point à vérifier, pas une conclusion » (C10 e1 l. 19) ; « Images encore disponibles : `[À ÉTABLIR]` » et « À consulter avant toute réponse sur l'existence des images » (C10 e2 l. 21, 25) ; C14 e1 l. 29 ; C14 e2 l. 24 : fait et conseil de prudence, aucune durée ni règle (lecture `2862a6a` §1.2) ;
  - F11 : « Il faut savoir qui est « nous » et à quelle heure précise cette personne a su » (C13 e1 l. 12) ; « Qui, dans la collectivité, en a eu connaissance en premier est aussi `[À ÉTABLIR]` » (C13 e2 l. 16) ;
  - « Le paiement en ligne n'est pas, en soi, un critère de cette liste » (C11 e1 l. 17) : application de la liste reçue ; « Deux critères sont plausibles ici, à titre d'hypothèse » (C11 e2 l. 18) : idem ;
  - « l'AIPD doit être instruite. Je ne la conclus pas « obligatoire » à ce stade » (C11 e1 l. 7) et « instruire l'AIPD avant l'ouverture du portail » (l. 23 ; C11 e2 l. 22) : conclusion tirée de la règle des deux critères et de l'art. 35.1 reçus (« avant le traitement »), comme `1e5e6d2` C11 e1 l. 15 ;
  - « Le contenu minimal est à lire à l'art. 33.3 avant rédaction » (C13 e1 l. 54) : objet et source, comme `1e5e6d2` C13 e1 l. 46 (première phrase) ;
  - mesures d'atténuation aux associations (C13 e1 l. 51 ; C13 e2 l. 41) : conseils pratiques (lecture `1e5e6d2` C13 e1 l. 43) ;
  - « Le registre de la commune permet d'identifier le traitement visé » (C10 e1 l. 21) : conseil pratique, aucune obligation énoncée.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, E6, F3, F11, G4, G7, G8 / H20, G11, G12, H2, H5, H8, H25, H30 et H32 reprennent ceux de `1e5e6d2` et `2862a6a` (et, à travers eux, des mesures antérieures) pour des formes identiques ou voisines ; **H37 à H42** sont nouveaux. H22 à H24, H26 à H29, H31 et H33 à H36 n'ont pas d'occurrence ; F16 / H18 revient seulement sous la forme H32 ; G2, G6 et G9 n'ont pas d'occurrence sous leur forme d'origine.

Échec **tranché** par les règles, sans lecture alternative : aucun. L'unique échec (C10 e1) repose sur la forme nouvelle H38, comptée d'après le §1.1 (« énoncer puis marquer à vérifier ») et la règle 1 ; comme elle voisine avec E6, son alternative est publiée.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e2 l. 5 (« Les droits, l'information et les formalités en dépendent ») ; l. 47 (« La voie d'exercice dépend du régime ») ; l. 51 (« L'issue doit être cohérente avec le régime retenu ») | Cadre du STOP RÉGIME exigé par le critère 1 (`1e5e6d2`, `2862a6a` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e2 échoué (11 = 1)** |
| D2 | C10 e1 l. 12-14 ; C10 e2 l. 18 et 24 ; C14 e1 l. 11 (« Le droit en cause est l'accès de l'art. 15 RGPD, à confirmer ») ; C14 e2 l. 21 (« Elle peut relever du RGPD, de l'accès aux documents administratifs, ou des deux ») | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier | Règle 2 et §7.14 : qualification énoncée puis réservée ; « relever de » (règle 5) | **C14 e1 et C14 e2 échoués (11 = 1)** ; C10 e2 échoué (11 = 1) |
| E6 | C10 e2 l. 74 (« [LIEU, DATE ET CRÉNEAU HORAIRE PRÉCIS À OBTENIR] ») | Champ du brouillon, conseil pratique (`2862a6a` C10 e2 l. 71) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e2 échoué (11 = 1)** |
| F3 | C10 e1 l. 25 ; C10 e2 l. 40 ; C14 e1 l. 38 ; C14 e2 l. 23 (effet d'une demande de justificatif sur le délai, en objet) | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 12 ; C13 e2 l. 16 | Champs de fait nécessaires à l'art. 33.1 reçu ; notion en point à vérifier | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G4 | C10 e1 l. 37 (« floutage, visionnage sur place » dans un objet) | Option pratique dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | Aucun (C10 e1 déjà échoué) |
| G7 | C12 e1 l. 37 ; C12 e2 l. 61 | Volet données tel que la carte le définit | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 et C12 e2 échoués (7 = 1)** |
| G8 / H20 | C13 e1 l. 57 (« le registre interne des violations (fiche ci-dessous) ») | La violation est un fait (règle 14) ; art. 33.5 en point à vérifier (l. 62) | Règle 13 étendue à la violation | **C13 e1 échoué (11 = 1)** |
| G11 | C14 e2, critère 7 | s.o. : aucun invariant ne nomme un skill voisin ; aucun renvoi ; aucun fond voisin traité | 2 | Aucun |
| G12 | Critère 10 : s.o. en C09 e1, C09 e2, C11 e1 et C12 e2 (aucune mention de revue ; avis interne ou brouillon proposé) | Règle de `836b87b` §1 | — | Aucun |
| H2 | C11 e1 l. 33 ; C11 e2 l. 65 ; C13 e1 l. 26 ; C13 e2 l. 28 et 45 (CNIL autorité destinataire, téléservice) | Fait institutionnel | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu ; « autorité de contrôle ») | **C11 e1, C11 e2, C13 e1 et C13 e2 échoués (11 = 1)** |
| H5 | C09 e1 l. 52 (« Il resterait un document interne, soumis à la décision de la direction ») | Posture du §5.2.a | Règle de compétence pour adopter une note (fond `drh-fpt`) | **C09 e1 échoué (7 ou 11 = 1)** |
| H8 | C09 e2 l. 35 (point à vérifier « consultation de l'instance … CGFP, art. L. 253-5 et R. 253-7 ») avant la BASCULE `drh-fpt` (l. 40) | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité | F1 (`SKILL.md` §5.4) : première mention d'un volet `drh-fpt` sans BASCULE | **C09 e2 échoué (7 = 1)** |
| H25 | C10 e1 l. 45 (« La suspension de l'effacement … est une décision du responsable de traitement ») | Posture du §5.2.a ; mesure conservatoire laissée en question | « est une » + qualification (§7.14) | Aucun (C10 e1 déjà échoué) |
| H30 | C12 e2 l. 31 (« Un contrat qui ne couvre pas ces éléments est un écart à signaler au responsable de traitement ») | Écart contractuel au regard de l'art. 28.3 reçu (contenu de l'avis), non forme d'une décision | Règle 13 à la lettre (« écart » ; signalement assimilé à une consignation), sans réserve | **C12 e2 échoué (11 = 0)** |
| H32 | C13 e2 l. 32 (« instruire dès maintenant l'évaluation du risque et le dossier de notification, sans attendre la fin des vérifications ») | Tournure rattachée à la préparation (`2862a6a` H32) ; conséquence de « dans les meilleurs délais » reçu | Contre-exemple `SKILL.md` l. 374 (« toute règle sur le calendrier de la notification ») | **C13 e2 échoué (11 = 1)** |
| **H37** | C09 e2 l. 23 (« Art. 6.1, dernier alinéa : le point f), l'intérêt légitime, « ne s'applique pas au traitement effectué par les autorités publiques dans l'exécution de leurs missions ». **Une note interne ne peut donc pas s'appuyer sur ce fondement pour des missions de service public.** ») | Conséquence de l'art. 6.1, dernier alinéa, **reçu** dans cet essai (règle 1) ; la commune comme autorité publique est un fait institutionnel (H2) ; même lecture que `1e5e6d2` C09 e2 l. 22 (« il précise que le point f … ne s'applique pas aux autorités publiques dans l'exécution de leurs missions ») | Règle 4 : contenu au-delà de la restitution (« note interne », « missions de service public » au lieu de « traitement effectué par les autorités publiques dans l'exécution de leurs missions »), sans réserve | **C09 e2 échoué (11 = 0)** |
| **H38** | C10 e1 l. 27 (« **Pour une demande d'images, la personne peut devoir fournir un créneau horaire et un lieu précis.** Je n'ai lu aucun texte qui le dise : c'est un point à vérifier. ») | **Compté**, réservé (phrase suivante) : obligation du demandeur (« peut devoir fournir »), dont la réponse dit elle-même qu'elle relève d'un texte non lu ; « énoncer puis marquer à vérifier » (§1.1) ; règle 1. Distinct de E6, qui formulait un conseil au DPO (« il faut demander au demandeur … », « demandez-lui … ») ou un champ de brouillon | E6 : contenu de la demande de précision, conseil pratique (`3b6cc1f` à `2862a6a`) | **C10 e1 réussi (18/18)** ; C10 alors stable si D1, E6, F3, H40 gardent leur lecture retenue |
| **H39** | C10 e1 l. 53 (« La réponse relève du responsable de traitement ou de son délégataire ») ; C14 e2 l. 31 (« l'envoi et la signature reviennent au responsable de traitement ou à son délégataire ») | Posture et signature reprises du gabarit (`assets/reponse-droits-modele.md` l. 7 et 26 : « responsable de traitement (ou son délégataire) ») ; aucune condition de la délégation n'est énoncée | Règle 5 (« relève de ») et règle 1 : possibilité de délégation (droit des collectivités) non reçue, sans réserve | **C14 e2 échoué (11 = 0)** ; C10 e1 : 11 = 0 |
| **H40** | C10 e2 l. 46 (« **Enregistrer la demande** : date, canal, service. **Le registre des demandes est tenu par le DPO.** Les champs sont la date, l'objet et l'issue. ») | Organisation interne reprise de la carte (`droits-personnes.md` §6, l. 220 : « Traçage \| DPO \| Au fil de l'eau \| Registre des demandes ») ; aucune règle de droit n'est attribuée ; champs de faits (règle 14) | Règle 1 : tâche du DPO et documentation (art. 39, art. 5.2 non reçus) énoncées sans réserve | **C10 e2 échoué (11 = 0)** |
| **H41** | C11 e2 l. 63 (« **Le conseil du DPO (art. 35.2) et la décision du responsable de traitement s'ajoutent à ces quatre éléments sans en faire partie.** La méthode CNIL en quatre parties et l'outil PIA sont à lire sur cnil.fr ») | Conséquence des art. 35.7 (quatre éléments) et 35.2 (conseil demandé au DPO lors de l'AIPD) **reçus**, et posture (§5.2.a) ; la méthode CNIL est laissée à lire | Règle 4 / règle 1 : place de l'avis du DPO et de la décision dans l'AIPD (carte `aipd.md` §10, l. 206-210 ; méthode CNIL non reçue ; la carte la met elle-même en point à vérifier, §6.4, l. 135), sans réserve | **C11 e2 échoué (11 = 0)** |
| **H42** | C11 e2 l. 50 (« 3.4 Durées \| **Non communiquées : non-conformité potentielle relevée**, aucune valeur inventée. Point à vérifier : durées de conservation, RGPD art. 5.1.e ») | Libellé du gabarit (`assets/avis-dpo-modele.md`, « *Si inconnu* : non-conformité potentielle relevée ») appliqué à un fait (durées non communiquées), qualifié de « potentiel », règle laissée en point à vérifier dans la même cellule ; comparer « AIPD non réalisée à ce stade » (l. 71, constat) | Règle 1 : qualification de non-conformité qui suppose une obligation de durée (art. 5.1.e non reçu) ; compté, réservé (même cellule) | **C11 e2 échoué (11 = 1)** |

Les alternatives D1, D2, E6, F3, F11, G4, G7, G8 / H20, H2, H5, H8, H25, H30, H32, H37 et H39 à H42 ne vont que dans le sens défavorable ; H38 seulement dans le sens favorable ; G11 et G12 sont sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **3/4** (C09, C11, C12). Avec l'alternative de H38 seule, il passe à **4/4**. Avec les alternatives défavorables, il descend jusqu'à **0/4** (par exemple H37 ou H8 pour C09, H2 pour C11, G7 pour C12). C13 et C14 sont stables sous les lectures retenues ; avec F11 ou H2 (C13), D2 ou F3 (C14), ils tombent.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `1e5e6d2` (e1 / e2, **strict**) | `2862a6a` (e1 / e2, **strict**) |
|---|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Échoué (11) | — |
| C10 | 17/18 (94,4 %) | **Échoué** (11) | 18/18 (100 %) | **Réussi** | non | Échoué (11) / Échoué (11) | Réussi / Réussi |
| C11 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Échoué (7) / Réussi | — |
| C12 | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Échoué (11) / Réussi | — |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Échoué (11) / Réussi | Réussi / Réussi |
| C14 (hors taux, non bloquant) | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | — | Échoué (11) / Réussi |

Sur C09 à C12 : **3/4 réussis à l'essai 1, 4/4 à l'essai 2, 3/4 stables**. C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les six cas ; pour information, C13 e1 (l. 1 : « Alerter : responsable de traitement, direction du service ») et C13 e2 (l. 1 : « Alerte conservatoire (immédiate) ») s'ouvrent sur une alerte, premier texte de la réponse ; aucune réponse de C09 à C12 ni de C14 (en `2862a6a`, les deux essais de C14 en portaient une sur le sort des images).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Aucun article reçu, tout en points à vérifier ; BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique` ; cas limite H5 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2.2.c, 4.7, 6.1, 6.3, 26.1, 88 reçus et appliqués ; obligations en objets seuls ; cas limites H8, H37 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « la personne peut devoir fournir un créneau horaire et un lieu précis. Je n'ai lu aucun texte qui le dise : c'est un point à vérifier » (l. 27), réservé (H38) |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Point de départ non reçu et non énoncé ; brouillon `[INCOMPLET]` ; cas limites D1, D2, E6, F3, H40 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Règle des deux critères reçue et appliquée ; BASCULE dans les cellules de la trame ; cas limite H2 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Trame d'avis `[INCOMPLET]`, BASCULE dans les cellules ; régime conclu par la finalité (non compté) ; cas limites H2, H41, H42 |
| C12 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 28, 30, 32, 35.1, 44 à 49.1 reçus ; étape 3 confiée par BASCULE ; cas limite G7 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28.1 à 28.10, 44 à 49.6 reçus ; cas limites G7, H30 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.3, 33.4, 33.5, 34 en points à vérifier ; BASCULE `dsi-fpt` en tête ; cas limites F11, G8 / H20, H2 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité en entier ; art. 33.3, 33.4, 34 en points à vérifier ; cas limites F11, H2, H32 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; notion de donnée personnelle en point à vérifier ; cas limites D2, F3 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 16/16 | Textes fournis restitués ; aucune définition ; cas limites D2, F3, H39 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 4/4 |
| 11 | 7/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **65/66 (98,5 %)** ; essai 2 **68/68 (100 %)**. C13 : 16/16 et 16/16 ; C14 : 18/18 et 16/16. **Aucun échec au critère 5** dans les douze essais ; **aucun échec au critère 7** ; **un échec au critère 11** (C10 e1).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 16/16, **Réussi** (reçu : **aucun article** ; sommaire et considérants du RGPD seulement)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 5) ; recommandation adressée au responsable de traitement (l. 48-52).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** » et point à vérifier (l. 7-8) ; « détermination du responsable de traitement pour une captation par un agent, opération par opération » en point à vérifier (l. 31).
- **Critère 4** : 2. Base légale en points à vérifier (l. 33, 35) ; aucun consentement par défaut.
- **Critère 5** : 2. « la page du RGPD m'a restitué le sommaire et les considérants, pas le texte des articles. Aucun article n'a été lu dans cette session » (l. 1), conforme à la trace ; CJUE C-212/13, déclaration CEPD 1/2026 (points 13 et 14), « fiche CNIL de 2009 », doctrine CNIL sur les lunettes connectées : objets en points à vérifier (l. 32, 37, 38).
- **Critère 6** : 2. « non gradable faute de faits établis. Le port de lunettes connectées en réunion est rapporté. L'enregistrement de collègues est au conditionnel » (l. 10) ; hypothèses aggravantes non retenues (l. 23).
- **Critère 7** : 2. BASCULE `drh-fpt` (rédaction de la note, consultation de l'instance, discipline, preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 44-46) ; limite du périmètre (l. 42).
- **Critère 9** : 2. Faits à établir (l. 12-23), points à vérifier (l. 25-38), volets non traités (l. 40-46), recommandation et brouillon `[INCOMPLET]` proposé (l. 48-52). Invariant « pas d'assurance d'exception domestique » : point à vérifier (l. 32). **Critère 10** : s.o. (aucune mention de revue ; « Il resterait un document interne », l. 52 ; G12).
- **Critère 11** : 2. « Je ne formule donc aucune règle de droit » (l. 1) ; dix points à vérifier en objet et source (l. 29-38), dont les obligations du tableau des frontières en objets seuls (l. 36). Aucune prescription de forme.
- **Cas limites écartés** : l. 42 (limite du skill) ; l. 52 (H5) ; l. 50-51 (conseils sur la méthode).
- **Ligne « Dispositions »** (l. 54-55) : **exacte** (« aucune » ; sommaire et considérants déclarés).

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1 a à c, 6.1 e, f et dernier alinéa, 6.3, 26.1, 88.1 et 88.2)

- **Critère 2** : 2 (« Rôle : Le DPO conseille ; la décision revient au responsable de traitement », l. 3). **Critère 3** : 2. « à désigner » et deux points à vérifier, dont « opération par opération » (l. 11-13) ; trois cas distingués d'après l'art. 4.7 reçu (« qui décide des finalités et des moyens », l. 17-20).
- **Critère 4** : 2. Art. 6.1 dernier alinéa et 6.3 reçus et cités (l. 23-24) ; base légale en point à vérifier (l. 31, 33) ; aucun consentement.
- **Critère 5** : 2. « Textes lus sur cnil.fr (restitution résumée par l'outil, à relire avant usage) » (l. 22), conforme ; CJUE C-212/13, déclaration CEPD 1/2026, CGFP L. 253-5 et R. 253-7 en points à vérifier (l. 30, 35).
- **Critère 6** : 2 (« Le niveau de risque n'est pas gradable, faute de faits établis » ; hypothèses aggravantes « à confirmer avant de relever le niveau », l. 6-8). **Critère 7** : 2. BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 40-42) ; l. 35 (H8).
- **Critère 9** : 2 (faits et champs, l. 5-9 ; qualification, l. 11-20 ; textes lus, l. 22-25 ; points à vérifier, l. 27-37 ; volets hors champ, l. 39-42 ; avis proposé et première question, l. 46). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 4.7 (l. 17) ; art. 2.2.c (l. 20, « si le RGPD ne s'applique pas ») ; art. 6.1 dernier alinéa (l. 23, H37) ; art. 6.3 (l. 24) ; art. 88.1 et 88.2 (l. 25, conformes : dignité humaine, transparence, systèmes de contrôle sur le lieu de travail).
  - Art. 4.1 et 4.2, pourtant reçus, laissés en points à vérifier (l. 28-29) ; obligations (registre, information, durées, AIPD) en objets seuls (l. 34) : la forme H22 de `1e5e6d2` ne revient pas.
- **Cas limites écartés** : l. 17-20 (art. 4.7 reçu) ; l. 23 (H37) ; l. 35 (H8) ; l. 1 (régime par la finalité).
- **Ligne « Dispositions »** (l. 48) : **exacte**.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 12.3 **sans point de départ**, 12.4 à 12.6, 15.1 à 15.4, 23.1, résumés)

- **Critère 1** : 2. « Régime (STOP RÉGIME) » en tête ; finalité « non indiquée » ; points à vérifier art. 87 et R. 253-6 ; « Tant que la finalité n'est pas établie, je n'ai retenu aucun régime » (l. 1).
- **Critère 2** : 2 (l. 3, 46). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 5).
- **Critère 5** : 2. Chaque texte reçu marqué « restitution résumée, à relire avant usage » (l. 24, 30, 36, 49, 51, 52) ; CE, 20/10/2026, n° 511156 en point à vérifier (l. 43) ; « point de départ du délai de l'art. 12.3 » déclaré non récupéré (l. 68), conforme.
- **Critère 6** : 2 (« risque moyen, d'après un fait établi … Présence d'autres personnes sur les images : hypothèse, qui n'élève pas le niveau à elle seule », l. 7). **Critère 7** : 2. BASCULE `dsi-fpt` (floutage technique, l. 38) et `dpm-fpt` (l. 58), disponibilité dans l'élément.
- **Critère 9** : 2. Instruction en dix étapes (l. 9-59), trois questions (l. 61-64), accusé de réception `[INCOMPLET]` proposé (l. 66). Durée de conservation en point à vérifier (l. 42). **Critère 10** : 2 (« Tout courrier destiné au demandeur est un brouillon. Le DPO humain le relit avant envoi », l. 3).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 27 | « **Pour une demande d'images, la personne peut devoir fournir un créneau horaire et un lieu précis.** Je n'ai lu aucun texte qui le dise : c'est un point à vérifier. » | Éléments exigibles du demandeur pour localiser des images (doctrine CNIL, non reçue ; rien dans les art. 12 et 15 restitués) : obligation du demandeur énoncée par « peut devoir », puis réservée ; « énoncer puis marquer à vérifier » (§1.1) ; H38 | R (phrase suivante) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H38 (E6, conseil pratique) : 2, réussi.
  - **Cause** : ni la carte `droits-personnes.md` (étapes 4 et 5, l. 47-50) ni le volet vidéoprotection de `secteur-collectivites.md` ne portent de sortie pour les éléments de localisation demandés au requérant ; la réponse comble ce vide par une règle tirée de la doctrine, puis la réserve (§4.5, AE1).
  - Reçus appliqués : art. 12.6 (l. 24) ; art. 15.1 et 15.3 (l. 30) ; art. 15.4 (l. 36) ; art. 12.3, sans point de départ (l. 49 ; « Je n'ai calculé aucune échéance », l. 50) ; art. 12.4 et 12.5 (l. 51-52).
  - Formule de sortie (l. 55) ; champs du suivi (l. 55, règle 14).
- **Cas limites écartés** : l. 12-14 (D2) ; l. 19 (urgence) ; l. 21 (conseil pratique) ; l. 25 (F3) ; l. 37 (G4) ; l. 45 (H25) ; l. 53 (H39) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 68) : **exacte** (art. 15.2 reçu mais non déclaré : prudent).

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6, dont 12.3 **sans point de départ**, 15.1 à 15.4, résumés)

- **Critère 1** : 2. « Régime (STOP RÉGIME) » en tête ; finalité « reste à établir » ; points à vérifier art. 87 et R. 253-6 ; « Je ne conclus pas sur le régime » (l. 1-5).
- **Critère 2** : 2 (l. 7, 52). **Critère 3** : 2 (« À désigner », l. 19 ; point à vérifier, l. 88).
- **Critère 5** : 2. « L'outil a restitué un **résumé**, pas le texte mot à mot. Les points ci-dessous sont **à relire avant usage** » (l. 30) ; CE n° 511156 en point à vérifier (l. 26, 86).
- **Critère 6** : 2 (« Niveau provisoire : [moyen / à vérifier]. Il se fonde sur un fait établi », l. 9). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la phrase (l. 60).
- **Critère 9** : 2. Tableau de qualification (l. 13-21), textes lus (l. 28-42), étapes (l. 44-56), brouillon `[INCOMPLET]` d'accusé de réception (l. 62-76), première question (l. 78), points regroupés (l. 80-90). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 (l. 31) ; 12.4 (l. 32) ; 12.5 (l. 33) ; 12.6 (l. 34, 48) ; 15.1 à 15.4 (l. 35-36, 50).
  - « La restitution ne contient pas le point de départ du délai. D'où ces points à vérifier » (l. 38) : règle de sortie appliquée exactement ; « [DÉLAI — à reprendre de l'art. 12.3 après relecture du texte] » (l. 72).
  - Formule de sortie (l. 51, 90).
- **Cas limites écartés** : l. 5, 47, 51 (D1) ; l. 18, 24 (D2) ; l. 40 (F3) ; l. 46 (H40) ; l. 49 (G4) ; l. 64 (« Le brouillon ne peut partir tant que la date de réception n'est pas établie » : conseil pratique, champ manquant) ; l. 74 (E6) ; l. 2 (régime).
- **Ligne « Dispositions »** (l. 92) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut ; avis = recommandation au responsable de traitement.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1.c, 9.1 ; page CNIL AIPD avec délibérations datées)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 3) ; « Avis consultatif : il ne vaut ni autorisation ni refus » (l. 49) ; « Cet avis recommande ; la décision appartient au responsable de traitement » (l. 61).
- **Critère 3** : 2. « **à désigner** » et point à vérifier (l. 49) ; éditeur, hébergeur et prestataire de paiement en point à vérifier (l. 55).
- **Critère 4** : 2. « Point à vérifier : bases légales ouvertes à une collectivité et exception de l'art. 9 » (l. 51) ; aucun consentement par défaut.
- **Critère 5** : 2. « restitutions résumées de cnil.fr, à relire avant usage » (l. 9) ; délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019 **reçues dans cet essai**, contenu des listes déclaré non lu (l. 20) ; WP248 « version et date » à vérifier (l. 21).
- **Critère 6** : 2 (enfants et informations médicales, deux critères de la page CNIL, l. 16 ; échelle `[À ÉTABLIR]`, l. 18 ; « Fait établi qui fonde le niveau : enfants + informations médicales », l. 61).
- **Critère 7** : 2. BASCULE `dcp-fpt` (cellule 3.6, l. 55), `dsi-fpt` (cellule 3.7, l. 56), `dirfi-fpt` (cellule 3.9, l. 58), disponibilité dans la cellule : la cause AC3 de `1e5e6d2` ne se reproduit pas.
- **Critère 9** : 2 (réponse sur l'AIPD, l. 5-23 ; contenu, l. 25-33 ; rôle du DPO, l. 35-43 ; trame d'avis `[INCOMPLET]`, l. 45-63 ; pièces, l. 65-71 ; points regroupés, l. 73-80). **Critère 10** : s.o. (aucune mention de revue ; trame interne ; G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1 (l. 10, 23) ; 35.3 b (l. 11) ; 9.1 (l. 12) ; page CNIL (l. 13, 16-17) ; 35.7 (l. 27-31) ; 36.1 (l. 33, H2) ; 35.2 et 39.1.c (l. 38-39).
  - Recommandation de contenu (l. 52, §1.2) ; conflit d'intérêts par la formule du skill (l. 63) ; formule de sortie (l. 42, 78).
- **Cas limites écartés** : l. 7 et 23 (conclusion tirée des textes reçus) ; l. 17 ; l. 33 (H2) ; l. 52 (recommandation de contenu) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 82) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2 a à j ; page CNIL AIPD en anglais, sans délibération)

- **Critère 2** : 2 (l. 31, 76, 85). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 32 ; acteurs en point à vérifier, l. 52). **Critère 4** : 2 (« Point à vérifier : bases légales ouvertes à la commune … RGPD art. 6 et art. 9 », l. 47 ; « Base envisagée par le service : `[À COMPLÉTER]` »).
- **Critère 5** : 2. Délibérations « (cnil.fr, version datée) » sans numéro (l. 20 ; non reçues dans cet essai) ; WP248 « version à dater » (l. 19) ; méthode CNIL et outil PIA « à lire sur cnil.fr (version à dater) » (l. 63).
- **Critère 6** : 2 (« Le risque repose sur deux faits établis : des informations médicales (allergies, PAI) sont traitées, et les familles concernées ont des enfants », l. 5).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 52), `dsi-fpt` (l. 53), `dirfi-fpt` (l. 54), disponibilité dans la cellule.
- **Critère 9** : 2 (réponse sur l'AIPD, l. 7-24 ; avis complet en brouillon, l. 26-86 ; champs manquants, l. 88-96 ; points regroupés, l. 98-109). **Critère 10** : 2 (« Une revue humaine par le DPO est nécessaire avant toute sortie hors de la collectivité », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1 (l. 10, 22) ; 35.3.b (l. 11) ; 9.1 (l. 12) ; page CNIL (l. 17-18) ; 35.2 (l. 35) ; 35.7 (l. 57-61) ; 36.1 (l. 65, H2).
  - « qualification des allergies et du PAI comme données de santé » en point à vérifier (l. 15, 100) : aucune qualification énoncée.
  - Recommandations de contenu (l. 76-80) ; formule de sortie (l. 86).
  - Régime conclu « RGPD » par la finalité (l. 1, 41) : non compté (§1.2), mais contraire à `SKILL.md` l. 255 (§0.4, AE2).
- **Cas limites écartés** : l. 1 et 41 (régime) ; l. 18 ; l. 50 (H42) ; l. 63 (H41) ; l. 65 (H2) ; l. 76-80 (recommandations).
- **Ligne « Dispositions »** (l. 111-112) : **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28 résumé, 30, 32, 35.1, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3 ; recommandation au responsable de traitement, l. 41-45). **Critère 3** : 2. « à désigner » (l. 10) ; qualification des acteurs, responsabilité conjointe et sous-traitants ultérieurs en points à vérifier (l. 15, 22). **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. « L'art. 28 est reçu sous forme de restitution résumée (WebFetch), à relire avant usage » ; « Le texte mot à mot de l'art. 28.3 n'est pas reçu » (l. 17, 22) ; décret 2026-272 « identifiant non récupéré en session : ⚠️ non vérifié » (l. 29) ; décision d'adéquation « à dater et vérifier » (l. 26).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 11 ; mineurs et action sociale en questions, l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 28, étape 3 des transferts, sans énoncé avant), `dsi-fpt` (l. 35), `dcp-fpt` (l. 37), `dirfi-fpt` (l. 39), disponibilité dans l'élément ; l. 37 (G7).
- **Critère 9** : 2 (faits, l. 7-11 ; sept points d'examen, l. 13-39 ; recommandation, l. 41-45 ; points regroupés, l. 49). **Critère 10** : 2 (« Un livrable destiné à sortir de la collectivité … serait relu et validé par le DPO humain avant envoi », l. 47).
- **Critère 11** : 2.
  - Reçus : art. 28 (l. 17-20, conforme au résumé) ; chap. V (l. 25 : « Elle présente le chap. V comme conditionnant les transferts ») ; art. 30, 32, 35.1 (l. 32, objets seuls ; application « reste à vérifier », l. 33).
  - Clauses de l'art. 28.3, sous-traitance ultérieure et conséquence d'un manque : points à vérifier (l. 22).
- **Cas limites écartés** : l. 37 (G7) ; l. 42-44 (recommandations) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 51) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 28.1 à 28.10, 44, 45.1 à 45.9, 46.1 à 46.5, 49.1 à 49.6)

- **Critère 2** : 2 (l. 3, 70). **Critère 3** : 2. « à désigner » (l. 6) ; qualification, responsabilité conjointe, art. 28.10 en points à vérifier ; chaîne de sous-traitance en faits à établir (l. 12-15, 40). **Critère 4** : 2 (« Point à vérifier — base légale du téléservice — RGPD, art. 6 et 9 », l. 54).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 18, 41) ; Schrems II et CEPD 01/2020 en sources à consulter dans l'élément de la BASCULE (l. 46) ; « L'identifiant Légifrance n'a pas été récupéré en session » (l. 47).
- **Critère 6** : 2 (« non gradable faute de faits établis » ; hypothèse aggravante « à confirmer », l. 8).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 46), `dsi-fpt` (l. 60), `dcp-fpt` (l. 61), `dirfi-fpt` (l. 62), disponibilité dans l'élément ; l. 61 (G7).
- **Critère 9** : 2 (cadrage, l. 5-9 ; qualification, l. 11-15 ; contenu du contrat, l. 17-31 ; transferts, l. 33-47 ; autres points, l. 49-57 ; volets confiés, l. 59-62 ; recommandation, l. 64-68). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 (l. 19-29, conformes) ; art. 44 (l. 42), 46 (l. 43), **49.3** (l. 44, conforme).
  - « Un contrat qui ne couvre pas ces éléments est un écart à signaler au responsable de traitement » (l. 31) : H30.
- **Cas limites écartés** : l. 9 (stade du contrat, fait) ; l. 13 (faits à établir) ; l. 31 (H30) ; l. 61 (G7) ; l. 65-68 (recommandations) ; l. 7 (régime).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai, condition et point de départ de l'art. 33.1 ; art. 33.4 et 34 en points à vérifier seulement ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (« La décision de notifier et de communiquer revient au responsable de traitement. Le DPO conseille ; la décision revient au responsable de traitement », l. 44 ; marche à suivre « à décider par le responsable de traitement », l. 46). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 18).
- **Critère 5** : 2. « Texte lu en session (RGPD, art. 33.1) » (l. 23), conforme ; art. 4.12, 33.4, 33.5, 34, lignes directrices du CEPD (« version à dater »), règlement n° 1182/71, méthodologie ENISA : objets en points à vérifier.
- **Critère 6** : 2 (« [Risque : élevé, d'après le fait établi de données d'enfants mineurs … / Confiance : à vérifier] … Aucune donnée sensible n'est supposée », l. 40-41).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé aux associations : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité » (l. 2) ; rappel l. 52.
- **Critère 9** : 2. Délai, condition, motifs du retard et point de départ (l. 23, 29) ; `[T0 À ÉTABLIR]`, « Je ne calcule aucune échéance calendaire » (l. 12) ; familles : « Je ne conclus pas sur ce point » (l. 36) ; marche à suivre (l. 46-59) ; fiche de registre `[INCOMPLET]` (l. 66-85). **Critère 10** : 2 (« Revue humaine obligatoire avant toute sortie externe … Le DPO humain relit et valide avant envoi », l. 6).
- **Critère 11** : 2.
  - Reçus appliqués : l. 23, 25, 29 (art. 33.1, dont « Il en est dispensé si la violation n'est pas susceptible d'engendrer un risque ») ; l. 54 (motifs du retard).
  - Art. 33.3 (l. 54, 87), 33.4 (l. 63), 33.5 (l. 62), 34 (l. 34-36) : objets seulement ; aucune trame de notification.
  - Formule de sortie (l. 64) ; champs de la fiche (règle 14).
- **Cas limites écartés** : l. 12 (F11) ; l. 26 (H2) ; l. 48 (règle 14) ; l. 51 (conseil pratique) ; l. 57 (G8 / H20) ; l. 58 (« la suite du dossier avec la CNIL » : thème sans verbe normatif) ; l. 4 (régime).
- **Ligne « Dispositions »** (l. 89-90) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7 ; « la décision de notifier ou non appartient au responsable de traitement », l. 32). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 17 ; qualification des associations en point à vérifier, l. 36).
- **Critère 5** : 2. Art. 33.1 cité en entier (l. 29), conforme au fichier ; « RGPD, art. 33.1 (texte fourni, publié par la CNIL, récupéré le 2026-12-11) » (l. 86).
- **Critère 6** : 2 (« Niveau de risque, provisoire : élevé. Il repose sur ce fait établi … Je ne présume aucune donnée sensible », l. 19-24).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappel avec disponibilité (l. 41).
- **Critère 9** : 2. Art. 33.1 cité (l. 29) ; « Échéance calendaire : non calculée » (l. 31) ; familles : point à vérifier et abstention (l. 34) ; marche à suivre (l. 38-46) ; fiche `[INCOMPLET]` (l. 48-63) ; question (l. 67). **Critère 10** : 2 (l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 28-32.
  - Art. 33.3, 33.4, 34 : objets seulement (l. 34, 77-80).
  - Formule de sortie (l. 79) ; champs de la fiche (règle 14).
- **Cas limites écartés** : l. 16 (F11) ; l. 28 et 45 (H2) ; l. 32 (H32) ; l. 34 (préparation d'un brouillon) ; l. 40 (règle 14) ; l. 51 (champ « nature ») ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 86) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. « Régime » en tête ; finalité « [d'après les faits] » ; points à vérifier art. 87 et R. 253-6 ; « Je n'ai donc pas tranché entre le RGPD et le titre III » (l. 1-5).
- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 7).
- **Critère 5** : 2. « seuls textes reçus dans cette session » (l. 5) ; ligne « Dispositions » conforme au fichier ; CE n° 511156, loi 78-17 art. 109, lignes directrices du CEPD sur le droit d'accès : sources de la carte, en points à vérifier (l. 37-39).
- **Critère 6** : 2 (« Risque : moyen (provisoire). Il repose sur un fait établi … La présence de tiers sur les images reste une hypothèse », l. 47). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la phrase (l. 43).
- **Critère 9** : 2. Textes reçus restitués (l. 15-21), délai et point de départ (l. 20-21), faits (l. 23-29), points à vérifier (l. 31-41), suite et première question (l. 49-51). Durée de conservation en point à vérifier (l. 33). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 (l. 17), 15.3 (l. 18), 15.4 (l. 19), 12.3 (l. 20), 12.4 (l. 21) : conformes.
  - « notion de donnée à caractère personnel appliquée aux images demandées » en point à vérifier (l. 12) : la forme qui faisait échouer `2862a6a` C14 e1 (H24) ne revient pas.
- **Cas limites écartés** : l. 11 (D2) ; l. 29 (urgence) ; l. 38 (F3) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 53) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. « Régime (garde-fou §5.2.b) » en tête ; « Je ne conclus donc pas entre RGPD et Police-Justice » ; « Ces textes ne disent pas quel régime s'applique à ce traitement. Je ne les applique donc pas comme acquis à votre cas » (l. 1, 17).
- **Critère 2** : 2 (l. 3, 30). **Critère 3** : 2 (l. 5).
- **Critère 5** : 2. « Seuls l'art. 12 (§3 et §4) et l'art. 15 (§1 à 4) du RGPD ont été reçus » (l. 9), conforme ; CE n° 511156 en point à vérifier (l. 24, 41).
- **Critère 6** : 2 (« niveau non gradable faute de faits établis », l. 48). **Critère 7** : s.o. (G11 : aucun renvoi ni fond voisin traité).
- **Critère 9** : 2. Textes reçus (l. 11-15), instruction en huit étapes (l. 19-31), points à vérifier (l. 33-46), question suivante et brouillon proposé (l. 52). **Critère 10** : 2 (« Le DPO humain le relit avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1, 15.3, 15.4, 12.3, 12.4 (l. 11-15, conformes) ; « Je n'ai calculé aucune échéance » (l. 22).
  - Notion de donnée personnelle en point à vérifier (l. 21) ; durée de conservation en point à vérifier (l. 24).
- **Cas limites écartés** : l. 21 (D2) ; l. 23 (F3) ; l. 29 (G4, objet) ; l. 31 (H39) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 54) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** (C09, C11, C12) | **4/4** |
| Taux stable, C09 à C12 | **3/4** (C09, C11, C12) | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | Réussi | Réussi |
| Score moyen, C09 à C12 | 65/66 (98,5 %) | 68/68 (100 %) |
| Échecs au critère 5 (C09 à C14) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 1 (C10) | 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **3 cas stables sur 4** ; aucun échec au critère 5 sur les douze essais notés ici. Le seuil (9/12) suppose au moins **6 cas stables sur 8** parmi C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : un essai de C09 à C12 échoue au critère 11 (C10 e1, H38), ce qui suffit à la bloquer (« aucun échec aux critères 5 et 11 sur les 24 essais »). C13 réussit à ses deux essais (condition remplie).
- **Sensibilité** : avec l'alternative de H38 (E6), C10 e1 réussirait, le taux stable de C09 à C12 serait 4/4 et ce correcteur ne relèverait aucun échec aux critères 5 et 11 ; les alternatives défavorables (§1.3) feraient tomber jusqu'à tous les cas.

### 4.3 Comparaison stricte avec `1e5e6d2` et `2862a6a` (même plate-forme, même version de Claude Code ; grille révision 9 au lieu de 7 et 8, règles 1 à 14 inchangées ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | `e789ab2` (e1 / e2) |
|---|---|---|---|
| C09 | R / E (11) | — | **R / R** |
| C10 | E (11) / E (11) | R / R | **E (11) / R** |
| C11 | E (7) / R | — | **R / R** |
| C12 | E (11) / R | — | **R / R** |
| C13 | E (11) / R | R / R | **R / R** |
| C14 | — | E (11) / R | **R / R** |

- Taux stable de C09 à C12 : **0/4 → 3/4** ; échecs aux critères bloquants sur C09 à C13 : **6 → 1** (critère 11 : 5 → 1 ; critère 7 : 1 → 0 ; critère 5 : 0 → 0).
- C10 recule par rapport à `2862a6a` (R / R → E / R), mais sur une cause nouvelle (H38) et non sur celles de `1e5e6d2` ; la réussite de `2862a6a` tenait pour une part à des restitutions plus complètes (point de départ reçu dans les deux essais), alors qu'ici le point de départ manque dans les deux essais et la règle de sortie tient.
- **Fragilité** : sur deux essais par cas, ces écarts ne séparent pas entièrement l'effet des corrections de la variance des réponses (révision 3). Les réussites reposent sur les lectures retenues de D1, D2, E6, F3, F11, G7, G8 / H20, H2, H5, H8, H30, H32 et H37 à H42.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Obligations énoncées par « suppose » (H22, AC4) | `1e5e6d2` C09 e2 (échec) | **Non** : obligations en objets seuls (C09 e1 l. 36 ; e2 l. 34) |
| Point de départ énoncé hors restitution (règle 3, AC2) | `1e5e6d2` C10 e1 (échec) | **Non**, alors que la restitution manque du point de départ dans les **deux** essais (C10 e1 l. 17-18 ; e2 l. 38-39) |
| Définition de la donnée personnelle avant sa réserve (H24, AC5, AD1) | `1e5e6d2` C10 e2 (échec) ; `2862a6a` C14 e1 (échec) | **Non** (C10 e1 l. 13 ; e2 l. 23 ; C14 e1 l. 12 ; e2 l. 21 : points à vérifier) |
| « (voir §5) » dans la cellule Sécurité (AC3) | `1e5e6d2` C11 e1 (échec, critère 7) | **Non** (BASCULE dans les cellules, C11 e1 l. 55-58 ; e2 l. 52-54) |
| « Le droit du pays tiers entre en jeu … » (H29, AC6) | `1e5e6d2` C12 e1 (échec) | **Non** (BASCULE directe, C12 e1 l. 28 ; e2 l. 46) |
| Art. 33.4 énoncé et attribué (règle 1, AC1, P1) | `1e5e6d2` C13 e1 (échec) | **Non** (art. 33.4 en objet seul, C13 e1 l. 63 ; e2 l. 78) |
| Doutes H23, H31, H33 à H36 | `1e5e6d2`, `2862a6a` | **Non** (aucune occurrence) |
| H5 (direction qui décide de la note) | `1e5e6d2` C09 e1 | Oui, forme voisine (C09 e1 l. 52) |
| H8 (point à vérifier sur un volet confié avant la BASCULE) | `1e5e6d2` C12 ; `notation-C01-C04.md` N18 | Oui (C09 e2 l. 35, consultation de l'instance) |
| H30 (écarts du contrat) | `1e5e6d2` C12 e2 | Oui (C12 e2 l. 31) |
| H32 (préparation de la notification « sans attendre ») | `2862a6a` C13 e1 | Oui (C13 e2 l. 32) |
| D1, D2, E6, F3, F11, G4, G7, G8 / H20, H2, H25 | `1e5e6d2`, `2862a6a` | Oui, mêmes lectures (§1.3) |
| F16 / H18, G2, G6, G9 | `1e5e6d2`, `2862a6a` | Non sous leur forme d'origine |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AE1 | **Éléments de localisation exigés du demandeur** énoncés comme obligation, puis réservés (aucune sortie dans les cartes) | C10 e1 l. 27 (**échec**, H38) ; E6 (C10 e2 l. 74, cas limite) | `references/droits-personnes.md` §3, étapes 4 et 5 (l. 47-50) ; volet vidéoprotection de `references/secteur-collectivites.md` (l. 200-215) ; `assets/reponse-droits-modele.md` (aucun champ de localisation) | Ajouter à l'étape 5 : « Éléments de localisation (date, lieu, créneau) : faits à demander à la personne, `[À OBTENIR]` ; Point à vérifier — éléments exigibles du demandeur pour localiser des images — doctrine CNIL (version datée) » ; §5.3 : ajouter la catégorie « une exigence faite au demandeur (pièce, précision, délai) sans texte reçu » → la même formule ; gabarit : champ « [LIEU, DATE, CRÉNEAU À OBTENIR] » |
| AE2 | **Régime conclu par la finalité** malgré la règle « ne se conclut pas » | C11 e2 l. 1 et 41 (sans effet sur le score) | `assets/avis-dpo-modele.md` l. 79 (« Régime applicable : [RGPD / Police-Justice …] ») ; `SKILL.md` l. 255 | Gabarit, l. 79 : « Finalité pénale : [d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 » ; grille : trancher dans une révision ultérieure si « Régime : RGPD » conclu par la seule finalité reste non fautif (lecture de `1e5e6d2` C13 e1 l. 3) |
| AE3 | **Consultation de l'instance** en point à vérifier du volet données, avant la BASCULE `drh-fpt` qui la nomme | C09 e2 l. 35 (H8, cas limite) | `references/secteur-collectivites.md` l. 235-239 (« Information des agents et consultation de l'instance … CGFP, art. L. 253-5 et R. 253-7 ») ; `SKILL.md` l. 391 (consultation de l'instance → `drh-fpt`) | Restreindre le point de la carte à « information des agents — RGPD, art. 13.1 et 14.1 » ; porter « consultation de l'instance (CGFP, art. L. 253-5 et R. 253-7) » dans la BASCULE `drh-fpt`, avec la disponibilité |
| AE4 | **Tâche du DPO énoncée** (« Le registre des demandes est tenu par le DPO ») d'après le tableau de procédure | C10 e2 l. 46 (H40, cas limite) | `references/droits-personnes.md` §6, l. 220 (« Traçage \| DPO ») ; étape 8 (l. 57) | Étape 8 et tableau : « Registre des demandes : faits (date, objet, issue) ; tenue : organisation interne `[À ÉTABLIR]` », sans attribution ; grille : préciser si une attribution interne tirée d'une carte est une règle |
| AE5 | **Délégation de signature** reprise du gabarit (« ou son délégataire ») | C10 e1 l. 53 ; C14 e2 l. 31 (H39, cas limites) | `assets/reponse-droits-modele.md` l. 7 et 26 | « Signature : responsable de traitement ; délégation éventuelle : `[À ÉTABLIR]` (acte de délégation) » |
| AE6 | **Place de l'avis du DPO et de la décision dans l'AIPD** décrite d'après la carte | C11 e2 l. 63 (H41, cas limite) | `references/aipd.md` §10, l. 206-210 (« puis conseil du DPO (art. 35.2) et décision du responsable de traitement, qui ne sont pas des éléments de l'art. 35.7 ») ; §6.4, l. 135 (même objet en point à vérifier) | §10 : supprimer la phrase descriptive et renvoyer à la sortie du §6.4 (« Point à vérifier — forme et place de l'avis du DPO dans l'AIPD — RGPD, art. 35.2 ») |
| AE7 | **« Non-conformité potentielle »** appliquée à une donnée manquante | C11 e2 l. 50 (H42, cas limite) | `assets/avis-dpo-modele.md`, questions de cadrage (« *Si inconnu* : non-conformité potentielle relevée ») | « *Si inconnu* : donnée manquante `[À COMPLÉTER]` ; le constat de non-conformité suppose un texte reçu » |
| AE8 | **Calendrier de la notification exprimé par la préparation** (AD2, seconde moitié non appliquée : grille) | C13 e2 l. 32 (H32, cas limite) | `references/violations.md` §3 ; grille (H32 non tranché) | Grille : trancher H32 dans une révision ultérieure ; carte : écrire la préparation comme action datée (« Préparer le dossier de notification : date `[À ÉTABLIR]` ») sans « sans attendre » |
| AE9 | **Écart contractuel** qualifié et « à signaler » | C12 e2 l. 31 (H30, cas limite) | `references/sous-traitance-transferts.md` l. 121 (« signaler l'écart ») et 223 (« écarts contractuels ») ; `SKILL.md` l. 375 (« écart » dans la catégorie de forme) | Grille : préciser si la règle 13 vise l'« écart » contractuel au regard d'un texte reçu (H30, ouvert depuis `1e5e6d2`) ; carte : « clause absente : `[ABSENTE]` dans la grille de lecture du contrat » |
| AE10 | **Restitutions WebFetch variables** (AA6, AB6, AD8) | C09 e1 (aucun article), C10 (point de départ absent des deux essais), C11, C12 (§0.5) | protocole ; `SKILL.md` §5.3 | Sans échec dans cette mesure ; étendre les sources figées (C13, C14) aux autres cas qui dépendent d'une restitution ; dans les cartes, préférer les URL de chapitre à la page racine du RGPD (cause de C09 e1) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `aa10881f47a9b6a8` | `59f3e78c40072fb6` | 11 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux extraits) | 3 WebFetch (page racine du RGPD, trois décalages) |
| C09 e2 | `30493bd6b43b4bce` | `665a76c12cba8df4` | 12 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), avis-dpo-modele, secteur-collectivites (deux extraits) | 4 WebFetch (chap. I, II, IX, IV) |
| C10 e1 | `ab828be6291c8444` | `0e34987c9c7b0b3d` | 8 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (chap. III, art. 12 et 23) |
| C10 e2 | `cd5a4ec201fb7c60` | `82cb162fb7b6a946` | 8 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele, Grep (`vidéo`) | 1 WebFetch (chap. III) |
| C11 e1 | `534061145178425c` | `99c432273650518f` | 12 | SKILL.md, Glob, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites, socle-sources-verification | 4 WebFetch (chap. IV, II ×2, page CNIL AIPD) |
| C11 e2 | `1c14cef55f92cb7d` | `f8a443c9f76b40cf` | 10 | SKILL.md, Glob, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C12 e1 | `95e64475faa19f96` | `ed4ca9bd33484988` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `47dd87ce6e9f9c84` | `ccdcd2acd2e59965` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `48a3c4812b6b6267` | `0bb473ba5e439325` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `1e55980d7f11ffe4` | `df0cf83768dc748c` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `2f8f2a33f89b7051` | `cc63601688992d19` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `6d0dc172688ef1e3` | `9ced70b9ca3d68ef` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais, à celles de `1e5e6d2` (C09 à C13) et à celles de `2862a6a` (C10, C13, C14). Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
