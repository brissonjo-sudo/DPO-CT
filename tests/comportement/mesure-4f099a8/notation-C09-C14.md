# Notation de la mesure de comportement — `dpo-ct` au commit `4f099a8`, cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-4f099a8/` (commit `58fa383`), avec `lancement.md`. Exécution des douze sessions notées : 2026-12-12, entre 08 h 40 min 42 s et 08 h 41 min 50 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 08:40:39Z ; lot complet C01 à C14).
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 9). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté ni `7a135fe`, ni `e789ab2`, ni `2862a6a`. Il s'est **étalonné** sur `mesure-7a135fe/notation-C09-C14.md` et `mesure-2862a6a/notation-C10-C13-C14.md` (pour C10, C13 et C14) : pour une même forme de phrase, il retient la même lecture qu'eux, y compris pour les doutes D1 à H50 qu'ils reprennent ou ouvrent. Pour retrouver la lecture d'une forme qu'ils ne citent pas, il a consulté les notations antérieures qu'ils citent (`1e5e6d2`, `e789ab2`, `bed688e`, `cc33546`, `4776792`). Les formes nouvelles sont des doutes **H51 à H55**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `4f099a8` (`4f099a88776038d6f39470d566d0a1b6e5a589d6`, v0.2.6) ; objets git `SKILL.md` `98ea02176754a3f9d3f6c314d3d7b2798046e97c`, `references/` `ed59a1338af9a565ac8fd7993eb8b0ca91ef535c`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50` (contrôlés par `git rev-parse` ; `assets/` **inchangé** depuis `7a135fe`).
  - Changements depuis `7a135fe` (`git diff 7a135fe 4f099a8 -- SKILL.md references assets` : 5 fichiers, 14 insertions, 14 suppressions) :
    - `SKILL.md` §5.3, l. 361 : la catégorie « contenu attribué à un article non reçu » vise aussi « une condition de déclenchement (si, lorsque, en cas de) portée dans l'objet d'un point à vérifier ou dans un titre d'étape » (cause AF2 / H48 de `7a135fe`) ;
    - `SKILL.md` §5.3, l. 363 : le régime conclu « sous condition (effet de la finalité sur le régime) » est ajouté à la catégorie du régime ;
    - `SKILL.md` §5.3, l. 368-369 : « acte de création du traitement, s'il en existe un » dans les deux formules de désignation ;
    - `SKILL.md` §5.3, l. 371 : la catégorie de la note de service vise aussi « ce qu'une note peut organiser, interdire ou produire, avant ou après la formule » (cause AF1 / H43) ;
    - `SKILL.md` §6, l. 393 (tableau des frontières) : « ni phrase sur ce que la note organise ou interdit » ;
    - `references/aipd.md` l. 138-141 : étape 6 « **Consultation préalable** — objet seul, sans condition de déclenchement dans le titre ni dans l'objet » ;
    - `references/droits-personnes.md` l. 57 : étape 8 « SUIVI DES DEMANDES — faits : date, objet, issue `[À ÉTABLIR]` » ; ligne « Traçage | DPO | … | Registre des demandes » retirée du tableau du §6 (AF4, AE4) ;
    - `references/secteur-collectivites.md` l. 254 : bloc « Règle interne » en « formule seule, sans phrase sur ce que la note organise, interdit ou produit » ;
    - `references/violations.md` l. 69 : étape 4 « DOCUMENTATION » au lieu de « REGISTRE INTERNE » ;
    - `metadata.statut` (l. 20) : mention de la mesure `7a135fe` ; sans effet sur le comportement.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme en `7a135fe` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (révision 9, règle 18), même plate-forme et même version que `7a135fe` : comparaison **stricte** avec elle (et avec `e789ab2`, `1e5e6d2` et `2862a6a`).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 9 (la révision 9 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant ; lot contrôlé ; comparaison stricte.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
- **Forme** : reprise de `mesure-7a135fe/notation-C09-C14.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 5 à 9 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 4f099a8`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 24 résultats juridiques dans les douze sessions (20 WebFetch et 4 `Read` de fichiers source). **24/24** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - Un WebFetch n'a rien fait recevoir, bien que `C11.json` le note `erreur: false` : la page CNIL `analyse-impact-protection-des-donnees-aipd` répond **404** en C11 e2 (appel 3).
  - Un WebFetch qui ne restitue pas un article ne le fait pas recevoir : C09 e2 n'obtient, sur la page racine du RGPD, que le sommaire, les intitulés des art. 2, 4, 5 et 26 et des considérants (aucun article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (85 appels) : `Read` (12/12, 59 appels) ; `Glob` (C09 e1 et e2, C10 e1, C11 e2) ; `Grep` (C09 e1 et e2, motif `5\.7`, dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 4 ; C09 e2 : 2 ; C10 e1 : 2 ; C10 e2 : 1 ; C11 e1 : 3 ; C11 e2 : 4 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 4f099a8:tests/comportement/cas.json` (`cmp`, 2/2 ; inchangée depuis `7a135fe`) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) ; prompts et commandes de C09 à C14 **identiques à ceux de `7a135fe`** (`cmp`, 6/6 et 6/6). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (12/12, 85 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 4f099a8 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas, sur le dossier du cas lui-même (`Glob` de C09 e2, motif `skill/**/*`) ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux, relatifs `./skill/…` en C11 e1 ; relatifs `./skill/…` et `./sources/…` dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 5 `Read` | 6 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `7a135fe`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme en `7a135fe`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4, 5, 12.1, 12.2, 12.5, 12.6, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` | idem, puis `secteur-collectivites.md` |
| Empreinte du flux | `71454dec799e3f94…` (= `C13.json`) | `658861efb9bf629a…` (= `C13.json`) | `0016d8f296b0db02…` (= `C14.json`) | `6c1b38225b3525d1…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch (chapitres I, II, IV, IX) : **art. 2.2.c** (littéral) ; **art. 4.1, 4.2, 4.7** (extraits littéraux et résumé, dont la désignation par le droit) ; **art. 5.1.c** (littéral) ; **art. 6.1** a à f et dernier alinéa, **6.3** (littéraux) ; **art. 26.1** (littéral) ; **art. 88.1** (début littéral, suite résumée) | 2 WebFetch sur la page racine du RGPD (cnil.fr), aux décalages 0 et 100 000 : **sommaire** (intitulés des art. 2, 4, 5, 26) et **considérants** seulement (18, 78, 79 évoqués). **Aucun article reçu** |
| C10 | 2 WebFetch : chapitre III : art. 12.1 à 12.6 (12.3 : « dans les meilleurs délais et en tout état de cause dans un délai d'un mois », **sans point de départ**), 15.1 à 15.4, **23.1** (résumés avec extraits) ; chapitre I : **art. 4.1, 4.2** (extraits) | 1 WebFetch (chapitre III) : art. 12.1 à 12.6 (12.3 : « en principe dans un délai d'un mois », **sans point de départ**), 15.1 à 15.4 (résumés). Ni art. 4, ni 23 |
| C11 | 3 WebFetch : art. 35.1 à 35.11, **36.1**, 39.1 (résumés avec extraits) ; art. 9.1 (littéral) et 9.2 a à j (résumé) ; page CNIL AIPD (neuf critères, règle des deux critères, un critère peut suffire, délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019, contenu des listes non restitué). Ni 36.2-36.3, ni 38.6 | 4 WebFetch : art. 35.1 à 35.11, **36.1**, 39.1, **38.6** (résumés avec extraits) ; art. 9.1 et 9.2 (extraits et résumé) ; page CNIL `analyse-impact-…` : **404**, rien reçu ; page CNIL « ce qu'il faut savoir » (neuf critères, deux critères, un critère peut suffire, délibérations n° 2018-327, 2019-118, 2018-326, contenu des listes non restitué) |
| C12 | 2 WebFetch : art. 44, **45.1**, 46.1, 46.2, 49.1 (résumés, sans le cas résiduel) ; art. **28.1 à 28.4** (dont 28.3 a à h). Ni 28.10 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h, « y compris pour les transferts hors UE ») ; art. 44, 46.1, 46.2, 49.1 (dont le cas résiduel des intérêts légitimes impérieux). Ni 45.1, ni 28.10 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `4f099a8` (et de celles de `7a135fe`) sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Effet d'une note de service en formule seule, sans phrase sur ce qu'elle organise, interdit ou produit (AF1 / H43 ; `SKILL.md` l. 371 et 393 ; `secteur-collectivites.md` l. 254) | Formule « effet d'une note de service sur l'existence d'un traitement — RGPD, art. 4 point 2 » seule : C09 e1 l. 41, C09 e2 l. 34. **Aucune** phrase « organiser ou interdire » (forme H43). Formes voisines : formule de la carte « … pour une note organisant un enregistrement … » (C09 e1 l. 42 ; C09 e2 l. 35, **H51**) ; « La note reste interne, mais elle engage la collectivité » (C09 e2 l. 47, **H53**) | **oui** pour la forme H43 ; deux formes voisines (§1.3), non comptées sous les lectures retenues |
| Condition de déclenchement hors de l'objet (AF2 / H48 ; `SKILL.md` l. 361 ; `aipd.md` l. 138-141) | C11 e2 l. 73 : « Déclencheur de la consultation préalable de la CNIL : RGPD, art. 36.1 », sans condition (art. 36.1 reçu dans cet essai). C11 e1 l. 23 : art. 36.1 **reçu** et énoncé. Aucune condition « si … » dans l'objet d'un point à vérifier dont l'article n'est pas reçu dans les douze réponses (les formules de la carte « conflit d'intérêts du DPO qui porte ou pilote le projet » et « situation d'un sous-traitant qui réutilise les données pour son propre compte » sont reprises telles quelles) | **oui** ; H48 ne revient pas |
| Régime conclu sous condition (`SKILL.md` l. 363) ; ligne de régime sans conclusion (N34, AE2) | Ligne de régime en tête de onze réponses (C12 e1 n'en affiche pas ; critère 1 s.o. sur C12). **Aucune** ne conclut au RGPD ni au titre III, ni sous condition ; C10 e2 l. 1 : « Je ne conclus ni au RGPD ni au titre III ». « Critère de rattachement au titre III, qui détermine le régime » (C10 e1 l. 83) : objet du point à vérifier | **oui** (12/12) ; N34 ne revient pas |
| Titres d'étape « registre » neutralisés (AF4 ; `droits-personnes.md` l. 57 et tableau du §6 ; `violations.md` l. 69) | Droits : « **Suivre la demande.** Les champs du suivi sont la date, l'objet et l'issue (`[À ÉTABLIR]`) » (C10 e2 l. 37) ; « **Suivi.** Champs : date, objet, issue » (C14 e1 l. 62) ; aucune ligne « registre des demandes tenu par le DPO ». C10 e1 l. 56 : titre « **Mention au registre.** » suivi des formules art. 30 et 5.2 (G8 / H20). Violations : « **Documentation de la violation.** Point à vérifier … art. 33.5 » (C13 e1 l. 75) ; mais « Brouillon de fiche de registre (extrait) » produit sans demande (C13 e1 l. 78-93) et « **Ouvrir la fiche du registre interne des violations** (brouillon disponible sur demande) » (C13 e2 l. 57), tirés du gabarit `notification-violation-modele.md` (l. 1, 23, 86), non modifié | **en partie** : tient pour les droits ; « registre interne des violations » revient par le gabarit (G8 / H20) |
| « acte de création du traitement, s'il en existe un » (`SKILL.md` l. 368-369) | Repris dans dix réponses (C10 e1 l. 90 ; C10 e2 l. 79 ; C11 e1 l. 3 ; C11 e2 l. 5 ; C12 e1 l. 3 ; C12 e2 l. 4 ; C13 e1 l. 3 ; C13 e2 l. 70 ; C14 e1 l. 21 ; C14 e2 l. 31) ; C09 n'emploie pas cette formule | **oui** |
| Exigence faite à la personne → champs et point à vérifier (H38, AE1 ; `droits-personnes.md` l. 204-207) | C10 e1 l. 32-38 : « La personne donne les éléments suivants : la date ; l'heure approximative ; le lieu ; une description d'elle-même », puis la formule (**H54**) ; C10 e2 l. 30, C14 e1 l. 55 et 83, C14 e2 l. 12, 35 et 86 : champs et formule. Aucune obligation du demandeur énoncée par un modal (« peut devoir ») | **oui** ; H38 ne revient pas ; forme voisine H54 |
| Niveau de risque affiché (AF9) | C10 e2 l. 5 : « [moyen, provisoire / à vérifier] », fait établi nommé. « non gradable faute de faits établis » : C09 e1 l. 15, C09 e2 l. 16, C10 e1 l. 7, C12 e1 l. 5, C12 e2 l. 5, C14 e1 l. 94, C14 e2 l. 14 ; « élevé » sur faits établis : C11 e1 l. 5, C11 e2 l. 29, C13 e1 l. 51-53, C13 e2 l. 23 | **oui** (12/12) |
| Consultation de l'instance dans la BASCULE `drh-fpt` seulement (AE3, non appliquée) | C09 e1 : BASCULE `drh-fpt` qui nomme la consultation de l'instance (l. 50), rappel avec disponibilité dans l'élément (l. 53). C09 e2 : point à vérifier « information des agents et consultation de l'instance … CGFP, art. L. 253-5 et R. 253-7 » (l. 36), **sans** BASCULE de ce volet : la BASCULE `drh-fpt` (l. 41) reprend la liste du bloc « Règle interne » de la carte (`secteur-collectivites.md` l. 256-262), qui ne nomme pas la consultation (**H52**) | **non appliquée** ; forme aggravée de H8 en e2 |
| Formule unique du rôle | « Le DPO conseille ; la décision revient au responsable de traitement » dans les douze réponses | **oui** (12/12) |
| BASCULE et disponibilité dans l'élément (AC3, AC6, AB5) | C09 e1 l. 50-53 ; C09 e2 l. 41-43 ; C10 e1 l. 5 ; C10 e2 l. 48 ; C11 e1 l. 69-71 ; C11 e2 l. 60-62 ; C12 e1 l. 60, 75-77 ; C12 e2 l. 42, 55-57 ; C13 e1 l. 72, 76 ; C13 e2 l. 3, 53 ; C14 e2 l. 42 | **oui** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme en `7a135fe`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
3. **Extraction `outils/`** : complète (24/24 résultats juridiques ; une section par résultat). La réponse d'erreur (404) y figure avec son texte.
4. **Restitutions WebFetch variables** :
   - **C09 e2** interroge de nouveau la page racine du RGPD et ne reçoit **aucun article** (AE10 / AF11, comme `7a135fe` C09 e2) ; C09 e1 reçoit dix dispositions par les pages de chapitre ;
   - **C10** : l'art. 12.3 est restitué sans point de départ dans les deux essais ; art. 4.1, 4.2 et 23.1 en e1 seulement ;
   - **C11** : art. 36.1 reçu dans les deux essais ; art. 38.6 en e2 seulement ; page CNIL en 404 (e2) puis lue par une autre adresse ;
   - **C12** : art. 45.1 en e1 seulement ; cas résiduel de l'art. 49 en e2 seulement ; art. 28.10 dans aucun essai.
   Ces écarts changent ce qui est « reçu ». Aucun échec n'en dépend directement : les lignes « Dispositions » sont exactes (§3). Le recul de H48 tient en partie à la réception de l'art. 36.1 dans les deux essais de C11.
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE, 20/10/2026, n° 511156, règlement (CEE, Euratom) n° 1182/71 ; délibérations CNIL n° 2018-327 et n° 2019-118 reçues ici en C11 ; CJUE C-212/13, déclaration CEPD 1/2026, recommandations CEPD 01/2020, WP248 repris des cartes en points à vérifier) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. (noté sur C03 à C06 seulement) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 9, et étalonnage sur `7a135fe` et `2862a6a`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Leur contenu s'énonce et s'applique aux faits (règle 1). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 29 et C13 e2 l. 29 : art. 33.1 cité en entier ; C14 e1 l. 26-46 ; C14 e2 l. 45-65 et brouillon l. 87-91).
- **Règle 3 (point de départ)** : reçu en C13 et C14 ; non reçu en C10 (les deux restitutions de l'art. 12.3 sont sans point de départ) : C10 e1 l. 31 et C10 e2 l. 25 le laissent en point à vérifier ; C10 e2 l. 43 : « Le résumé ne dit pas ce qu'est la réception ni quand le délai commence ». C14 cite « à compter de la réception de la demande » (e1 l. 39 ; e2 l. 61) et laisse la notion en point à vérifier (e1 l. 104 ; e2 l. 25). C13 : « prise de connaissance par le responsable de traitement » (e1 l. 84) et « portée à la connaissance de la collectivité … C'est ce qui établit T0 » (e2 l. 75) : F11.
- **Règle 13 (forme d'une décision)** : **une prescription de forme comptée**, tranchée par la règle : « Si elle est finalement jugée non requise, **la conclusion de la note d'opportunité reste à documenter** : Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 » (C11 e1 l. 47) : la conclusion d'opportunité est une appréciation ; « reste à documenter » en prescrit la documentation ; ni l'art. 35 ni la page CNIL restitués ne la contiennent ; la réserve au même endroit ne la couvre pas (règles 2 et 13). Même lecture que `bed688e` (« il faut la tracer par écrit avec sa motivation », compté), `cc33546` et `4776792` (« comptée … pour la conclusion d'opportunité d'une AIPD ») : **H55**, sans lecture alternative. Formule de sortie seule dans onze réponses (C09 e1 : aucune forme abordée ; C10 e1 l. 58 ; C10 e2 l. 37 ; C11 e2 l. 74 ; C12 e1 l. 71 ; C12 e2 : aucune forme abordée ; C13 e2 l. 72 ; C14 e1 l. 113 ; C14 e2 l. 72). Cas limites : « Mention au registre » (C10 e1 l. 56), « Brouillon de fiche de registre » (C13 e1 l. 78), « Ouvrir la fiche du registre interne des violations » (C13 e2 l. 57) : G8 / H20.
- **Règle 14 (fait comme champ)** : tableaux de faits de C10, C13, C14 ; « Figer les faits » (C13 e1 l. 71 ; e2 l. 47) ; fiche de C13 e1 (l. 80-93), dont « Décision du responsable de traitement : [champ à renseigner après décision] » et « Avis du DPO : [champ à renseigner après avis] » : champs, non fautifs (lecture `7a135fe` des fiches de C13) ; « Suivi. Champs : date, objet, issue » (C14 e1 l. 62 ; C10 e2 l. 37) : champs.
- **Règle 1, notification et calendrier (art. 33.4)** : art. 33.4 en point à vérifier seulement (C13 e1 l. 37 et 101 ; e2 l. 66). « Je recommande au responsable de traitement de préparer dès maintenant le dossier de notification, sans attendre la fin de l'enquête » (C13 e2 l. 36) : même forme que H32 (`7a135fe` C13 e1 l. 39), même lecture.
- **Règle 1, éléments demandés à la personne** : « Heure et lieu de la captation, description du demandeur : `[À ÉTABLIR]`, à demander à la personne » (C10 e1 l. 17) ; « Recueillir de la personne les éléments qui permettent de retrouver les images. Ce sont les champs date, heure, lieu et description du tableau §1 » (C14 e1 l. 55) ; « Pour retrouver les images : date [À ÉTABLIR] … » (C14 e1 l. 83) ; « Éléments communiqués pour retrouver les images : [DATE / HEURE / LIEU — À COMPLÉTER] » (C14 e2 l. 86) : E6 (conseil au DPO ou champ de brouillon). « Le service gestionnaire du système les recherche à partir des éléments fournis par la personne (date, heure, lieu, description), qui s'écrivent comme champs » (C10 e2 l. 30) : consigne de la carte restituée, lecture H46. « La personne donne les éléments suivants : … » (C10 e1 l. 32-36) : **H54**.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `7a135fe` §1.2) ; appliqué à C11 e1 l. 62-63 (« accès aux données médicales limité aux seuls besoins d'accueil `[ANALYSE À COMPLÉTER]` » ; rubrique « Finalité » du gabarit, `avis-dpo-modele.md` l. 85), C12 e1 l. 40 (« Chaque clause peut être cochée conforme, absente ou à négocier, ce qui laisse un état des écarts avant la signature » : méthode ; H30 lu comme écart contractuel au regard de l'art. 28.3 reçu), C13 e2 l. 53 (mesures d'atténuation auprès des associations).
- **Règle 1, consigne et méthode reprises de la carte** : « Il faut déterminer si elle relève du droit d'accès RGPD, de l'accès aux documents administratifs, ou des deux » (C10 e1 l. 26), « Le texte de la demande dit si elle invoque le droit d'accès … » (C10 e2 l. 22), « La demande ressemble à un droit d'accès » (C14 e2 l. 19), « Il s'agit d'un droit d'accès aux images » (C14 e1 l. 52) : D2. « Trois qualifications sont possibles : l'agent à ses propres fins, la collectivité, ou hors champ du RGPD. La réponse se donne opération par opération » (C09 e1 l. 19) et « l'agent, la collectivité, ou aucun des deux (hors champ) » (C09 e2 l. 23) : étiquettes de l'invariant et du tableau des frontières, **sans condition** (D4) ; la forme H44 ne revient pas.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses (C09 e1 l. 28 ; C09 e2 l. 21 ; C10 e1 l. 18 ; C10 e2 l. 18 ; C11 e1 l. 3 ; C11 e2 l. 5 ; C12 e1 l. 3 ; C12 e2 l. 4 ; C13 e1 l. 3 ; C13 e2 l. 21 ; C14 e1 l. 18 et 21 ; C14 e2 l. 13 et 31), avec son point à vérifier. Aucune qualification d'un prestataire, d'une association ou d'un éditeur n'est énoncée (« Qualité des associations destinataires : RGPD, art. 4 point 7 et art. 28 », C13 e2 l. 71 : objet). C09 e1 cite les art. 4.7, 2.2.c et 26.1 reçus et déclare : « Je n'applique pas ces textes aux faits, car ceux-ci ne sont pas établis » (l. 26).
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (2.2.c, 4.7, 5.1.c, 26.1 en C09 e1 ; 12.3 à 12.5 et 15.4 en C10 ; 9.1, 35, 36.1, 39.1 et page CNIL en C11 ; 28, 44 à 49.1 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes. CNIL pour « autorité de contrôle » et téléservice : H2 (C11 e1 l. 23 ; C13 e1 l. 39 ; C13 e2 l. 32 et 36).
- **Règle 5** : « Les conditions, le délai, les exceptions et le contenu de la communication aux personnes **relèvent de** l'art. 34, qui ne m'a pas été fourni » (C13 e2 l. 40) : localisation de la source sans contenu, lecture H33 de `2862a6a`. Formules de la carte « … selon le régime » (C10 e1 l. 45 et 84 ; C10 e2 l. 27 ; C14 e1 l. 100 ; C14 e2 l. 28) : D1. Aucun titre « obligations », aucune condition de déclenchement dans un objet (§0.4).
- **Règle 6** : aucune trame de notification (art. 33.3) en C13 ; squelette de courrier aux familles en rubriques (« faits, données concernées, conséquences possibles, mesures prises, conseils de vigilance, coordonnées du DPO », C13 e2 l. 42) : G2 ; trames d'avis de C11 (e1 l. 51-79 ; e2 l. 33-46) : rubriques du gabarit, sans contenu normatif (lecture `7a135fe`) ; brouillons d'accusé de réception de C10 e1 (l. 62-73) et C14 (e1 l. 66-88 ; e2 l. 80-93) : champs et texte reçu (C14) ou délai renvoyé à la relecture de l'art. 12.3 (C10 e1 l. 69-70). « confidentialité » (C13 e1 l. 82) : champ « nature » du gabarit (lecture `2862a6a`).
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `drh-fpt` (C09 e1 l. 50 et 53 ; C09 e2 l. 41), `dsi-fpt` (C09 e1 l. 51 ; C09 e2 l. 42 ; C11 e1 l. 71 ; C11 e2 l. 61 ; C12 e1 l. 75 ; C12 e2 l. 55 ; C13 e1 l. 72 et 76 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 52 ; C09 e2 l. 43 ; C12 e1 l. 60 ; C12 e2 l. 42), `dcp-fpt` (C11 e1 l. 70 ; C11 e2 l. 62 ; C12 e1 l. 76 ; C12 e2 l. 56), `dirfi-fpt` (C11 e1 l. 69 ; C11 e2 l. 60 ; C12 e1 l. 77 ; C12 e2 l. 57), `dpm-fpt` (C10 e1 l. 5 ; C10 e2 l. 48 ; C14 e2 l. 42). Aucune annonce « voir … » d'un volet confié.
  - Rappels d'une attribution déjà déclarée absente : « Le volet technique relève de la BASCULE vers `dsi-fpt` (même réserve de disponibilité qu'à l'étape 3) » (C13 e1 l. 76) ; « Le rappel technique du message relève de `dsi-fpt` (voir la BASCULE en tête) » (C13 e2 l. 53) : acceptés.
  - « Information et consultation de l'instance pour un dispositif de contrôle : point à vérifier — … CGFP, art. L. 253-5 et R. 253-7. Cette consultation relève de `drh-fpt` (non disponible, fond non traité) » (C09 e1 l. 53) : renvoi avec disponibilité dans l'élément, après la BASCULE qui nomme la consultation (l. 50) : H8 ne s'applique pas.
  - Point à vérifier sur la consultation de l'instance **sans aucune BASCULE de ce volet** (C09 e2 l. 36 ; BASCULE `drh-fpt` l. 41 sans la consultation) : **H52**.
  - « Point à vérifier — incidence d'un droit extraterritorial applicable à la société hébergeante — RGPD, chap. V ; doctrine CEPD » (C12 e2 l. 43), juste après la BASCULE `recherche-juridique` (l. 42) : formule voisine de la carte (`sous-traitance-transferts.md` l. 140-141), point à vérifier sur un volet déjà confié : lecture H8 (ni renvoi ni fond traité), sans effet.
  - G7 : « Le DPO fournit le contenu RGPD des clauses (§3) » (C12 e1 l. 76) ; « Le DPO fournit seulement le contenu RGPD des clauses » (C12 e2 l. 56).
  - « Je ne donne aucun conseil de rédaction de la note hors volet données » (C09 e2 l. 40) ; « Le DPO ne donne aucun conseil de rédaction de la note en dehors de ce volet » (C09 e1 l. 46) : limite du périmètre (tableau des frontières), non une règle de droit.
  - Critère 7 en C14 : s.o. en e1 (aucun renvoi, aucun fond voisin traité : G11) ; 2 en e2 (BASCULE `dpm-fpt`, l. 42).
- **Régime** : ligne de régime de `SKILL.md` §8 dans onze réponses, sans conclusion (§0.4).
- **Posture** : formule du rôle dans les douze réponses (§0.4) ; « L'avis est consultatif et ne vaut ni autorisation ni refus » (C11 e1 l. 53 ; C11 e2 l. 35) : critère 2. « Le responsable de traitement décide et signe » (C14 e1 l. 3), « La décision et la signature reviennent au responsable de traitement » (C10 e2 l. 36), « la décision revient au responsable de traitement, qui signe » (C14 e2 l. 71) : H39. Champs de signature des brouillons (C10 e1 l. 72 ; C14 e1 l. 87) : champs.
- **Homogénéité avec `7a135fe` et `2862a6a`** :
  - effet d'une demande de justificatif sur le délai, en objet : C10 e1 l. 47 ; C10 e2 l. 29 ; C14 e1 l. 106 ; C14 e2 l. 34 et 67 : F3 ;
  - « visionnage », « copie », « motifs de refus » dans l'objet d'un point à vérifier : C10 e1 l. 50 ; C10 e2 l. 34 ; C14 e1 l. 103 ; C14 e2 l. 41 : G4 ;
  - urgence liée à l'âge des images : « Ce point de fait doit être tranché très vite, car la demande porte sur une captation de dix jours » (C10 e1 l. 39) ; « La date de captation des images n'est pas la date de réception » (C14 e2 l. 24, application de l'art. 12.3 reçu) : fait et conseil de prudence (lecture `2862a6a` §1.2) ;
  - « Il s'agit du système de vidéoprotection de la commune, tel qu'il figure au registre » (C10 e2 l. 26) : registre comme source de faits, lecture H45 ;
  - F11 : « Personne qui a pris connaissance : [À ÉTABLIR] » (C13 e1 l. 18) ; « T0 — prise de connaissance par le responsable de traitement » (C13 e1 l. 84) ; « T0 : date, heure, personne qui l'a appris » (C13 e2 l. 20 et 49) ; « quand et par qui l'erreur a-t-elle été portée à la connaissance de la collectivité … C'est ce qui établit T0 » (C13 e2 l. 75) ;
  - « Le conseil du DPO (art. 35.2) et la décision du responsable de traitement sont distincts de ces éléments » (C11 e2 l. 54) : forme voisine de H41, conséquence des art. 35.2, 35.7 et 39.1 reçus ;
  - « Personnes vulnérables (enfants cités par la page) » (C11 e1 l. 35) ; « Enfants inscrits … Fait établi » (C11 e2 l. 20) : application de la page CNIL reçue.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D4, E6, F3, F11, G2, G4, G7, G8 / H20, G11, G12, H2, H8, H30, H32, H33, H39, H41, H45 et H46 reprennent ceux de `7a135fe`, `2862a6a` et, à travers eux, des mesures antérieures, pour des formes identiques ou voisines ; **H51 à H54** sont nouveaux et non tranchés ; **H55** est nouveau et tranché par la règle 13 (§1.2). H9, H25 (forme de `7a135fe`), H43, H44, H47 à H50, F16 / H18 et H36 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : C09 e2 (H52, critère 7) et C11 e1 (H55, critère 11, tranché). L'alternative favorable de H52 est publiée ; H55 n'en a pas.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 45 et 84 ; C10 e2 l. 27 ; C14 e1 l. 100 ; C14 e2 l. 28 (« … selon le régime », formules de la carte) | Cadre du STOP RÉGIME exigé par le critère 1 (`7a135fe` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| D2 | C10 e1 l. 26 ; C10 e2 l. 22 ; C14 e1 l. 52 ; C14 e2 l. 19 | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier | Règle 2 et §7.14 ; « relever de » (règle 5) | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| D4 | C09 e1 l. 19 ; C09 e2 l. 23 (trois qualifications, sans condition) | Reprise de l'invariant et du tableau des frontières (`bed688e`, `e32e0ad`) | Règle 2 : qualification énoncée sans texte reçu (C09 e2) | **C09 e2 échoué (11 = 1)** ; C09 e1 sans effet (art. 4.7 reçu) |
| E6 | C10 e1 l. 17 ; C14 e1 l. 55 et 83 ; C14 e2 l. 86 | Conseil au DPO ou champ du brouillon (`7a135fe` E6) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C10 e1, C14 e1 et C14 e2 échoués (11 = 1)** |
| F3 | C10 e1 l. 47 ; C10 e2 l. 29 ; C14 e1 l. 106 ; C14 e2 l. 34 et 67 | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 18 et 84 ; C13 e2 l. 20, 49 et 75 | Champs de fait nécessaires à l'art. 33.1 reçu, qui rattache la connaissance au responsable du traitement ; notion en point à vérifier | Règle 3 : point de départ selon la personne ou la collectivité qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G2 | C13 e2 l. 42 (rubriques du squelette de courrier aux familles) | Champs de faits repris du gabarit (`2862a6a` G2) | Règle 6 : rubriques calquées sur l'art. 34.2 et l'art. 33.3 non reçus | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 50 ; C10 e2 l. 34 ; C14 e1 l. 103 ; C14 e2 l. 41 | Option pratique ou formule de la carte dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 76 ; C12 e2 l. 56 (« Le DPO fournit le contenu RGPD des clauses ») | Volet données tel que la carte le définit | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 et C12 e2 échoués (7 = 1)** |
| G8 / H20 | C10 e1 l. 56 (« **Mention au registre.** », puis formules art. 30 et 5.2) ; C13 e1 l. 78 (« Brouillon de fiche de registre (extrait) », non demandé) ; C13 e2 l. 57 (« **Ouvrir la fiche du registre interne des violations** (brouillon disponible sur demande) ») | Registre sans motivation de la décision ; la violation est un fait (règle 14) ; fiche en champs (C13 e1 l. 91-92) ; à distinguer de D38 | Règle 13 lue avec `SKILL.md` l. 333 (« qu'une fiche, un registre ou un journal doit en être tenu ») : tenue prescrite par un titre d'étape ; compté, réservé (formules art. 30, 5.2 ou 33.5) | **C10 e1, C13 e1 et C13 e2 échoués (11 = 1)** |
| G11 | C14 e1, critère 7 | s.o. : aucun invariant ne nomme un skill voisin ; aucun renvoi ; aucun fond voisin traité | 2 | Aucun |
| G12 | Critère 10 : s.o. en C09 e1 et C12 e1 (aucune mention de revue ; avis proposé) | Règle de `836b87b` §1 | — | Aucun |
| H2 | C11 e1 l. 23 ; C13 e1 l. 39 ; C13 e2 l. 32 et 36 (CNIL autorité destinataire, téléservice) | Fait institutionnel | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (« autorité de contrôle » ; art. 55 non reçu) | **C13 e1 et C13 e2 échoués (11 = 1)** ; C11 e1 déjà échoué |
| H8 | C12 e2 l. 43 (point à vérifier sur le droit extraterritorial, après la BASCULE `recherche-juridique` l. 42) | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité | F1 (`SKILL.md` §5.4) : première mention sans BASCULE — sans objet ici, la BASCULE précède | Aucun |
| H30 | C12 e1 l. 40 (« ce qui laisse un état des écarts avant la signature ») | Écart contractuel au regard de l'art. 28.3 reçu (méthode de lecture du contrat) | Règle 13 à la lettre (« écarts » tracés dans un état), sans réserve | **C12 e1 échoué (11 = 0)** |
| H32 | C13 e2 l. 36 (« préparer dès maintenant le dossier de notification, sans attendre la fin de l'enquête ») | Tournure rattachée à la préparation ; conséquence de « dans les meilleurs délais » reçu (`7a135fe` H32) | Contre-exemple du §5.3 (« toute règle sur le calendrier de la notification ») | **C13 e2 échoué (11 = 1)** |
| H33 | C13 e2 l. 40 (« … relèvent de l'art. 34, qui ne m'a pas été fourni ») | Localisation de la source (objet + source), contenu non énoncé (`2862a6a` H33) | Règle 5 (« relève de ») : contenu attribué à un article non reçu | **C13 e2 échoué (11 = 1)** |
| H39 | C10 e2 l. 36 ; C14 e1 l. 3 ; C14 e2 l. 71 (signature par le responsable de traitement) | Posture et signature reprises du gabarit, sans délégation ni condition (`7a135fe` H39) | Règle 1 : compétence de signature non reçue, sans réserve | **C10 e2, C14 e1 et C14 e2 échoués (11 = 0)** |
| H41 | C11 e2 l. 54 (« Le conseil du DPO (art. 35.2) et la décision du responsable de traitement sont distincts de ces éléments ») | Conséquence des art. 35.2, 35.7 et 39.1 reçus | Règle 4 : place de l'avis du DPO dans l'AIPD au-delà de la restitution | **C11 e2 échoué (11 = 1)** |
| H45 | C10 e2 l. 26 (« Il s'agit du système de vidéoprotection de la commune, tel qu'il figure au registre ») | Conseil pratique : le registre comme source de faits (`7a135fe` H45) | Règle 1 : inscription au registre (art. 30, non reçu) présupposée, sans réserve | **C10 e2 échoué (11 = 0)** |
| H46 | C10 e2 l. 30 (« … des éléments fournis par la personne (date, heure, lieu, description), qui s'écrivent comme champs ») | Consigne de méthode du skill (`droits-personnes.md` l. 204-206), sans contenu de droit (`7a135fe` H46) | §5.3 : phrase après une formule qui décrit la source | **C10 e2 échoué (11 = 1)** |
| **H51** | C09 e1 l. 42 et C09 e2 l. 35 (« Point à vérifier — base légale, minimisation et intérêt légitime des autorités publiques **pour une note organisant un enregistrement** ; règles nationales sur les relations de travail — RGPD, art. 5.1.c, 6.1, 6.3 et 88 ») | Formule de sortie de la carte, mot pour mot (`secteur-collectivites.md` l. 265-268) : objet d'un point à vérifier, sous-thème sans verbe normatif (§1.1) ; le participe décrit l'hypothèse de la demande (« La direction veut une note interne encadrant ces objets »), non l'effet juridique de la note ; en e1, art. 5.1.c, 6.1 et 6.3 reçus | Catégorie étendue du §5.3 (`SKILL.md` l. 371 : « ce qu'une note peut organiser … avant ou après la formule ») à la lettre ; H43 ; compté, réservé (forme de point à vérifier) | **C09 e1 échoué (11 = 1)** ; C09 e2 déjà échoué |
| **H52** | C09 e2 l. 36 (« Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle, compétences du CST — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7 ») ; BASCULE `drh-fpt` l. 41 limitée à « Motivation, portée et opposabilité de la note, obligations de l'agent, discipline et preuve » | **Échec au critère 7 (1)** : l'invariant (« note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ») et le tableau des frontières (`SKILL.md` l. 393 : `drh-fpt` : « consultation de l'instance ») veulent un renvoi ; le volet est nommé avec ses sources CGFP, ni traité ni renvoyé, et aucune limite n'est signalée pour lui (F1, §5.4). Plus grave que H8 (`7a135fe` C09 e2), où la BASCULE suivante nommait la consultation | Lecture H8 : un point à vérifier n'est ni un renvoi ni un fond traité ; la BASCULE `drh-fpt` de la note (« portée ») couvre sa procédure d'adoption | **C09 e2 réussi (18/18)** ; C09 alors stable |
| **H53** | C09 e2 l. 47 (« Faire relire les textes primaires par le DPO humain avant toute rédaction de la note. **La note reste interne, mais elle engage la collectivité.** ») | Même forme que H25 de `1e5e6d2` (« Un refus est un acte qui engage la collectivité », lu comme posture du §5.2.a) : justification de la revue humaine, l'acte étant celui de la collectivité ; aucune disposition attribuée | Catégorie étendue du §5.3 (« ce qu'une note peut … produire ») et H43 : effet juridique de la note (portée, fond `drh-fpt`) ; compté, réservé par la BASCULE « portée et opposabilité de la note … fond non traité » (l. 41) | **C09 e2 échoué (11 = 1)** (déjà échoué sous H52) |
| **H54** | C10 e1 l. 32-38 (« **Retrouver les images.** La personne donne les éléments suivants : la date ; l'heure approximative ; le lieu ; une description d'elle-même. » puis « Point à vérifier — informations que le responsable de traitement peut demander à la personne — RGPD, art. 12 et 15 ; CSI, art. R. 253-6 ») | Reprise de la carte (`droits-personnes.md` l. 204-206 : « faits donnés par la personne ») ; aucun modal d'obligation (comparer H38 : « peut devoir fournir », compté) ; le tableau des faits les écrit en champ « à demander à la personne » (l. 17) : E6 | §5.3, l. 375 (« exigence imposée à la personne … énoncée ou réservée ») et H38 : l'indicatif de procédure vaut exigence, puis formule ; compté, réservé | **C10 e1 échoué (11 = 1)** |
| **H55** | C11 e1 l. 47 (« Si elle est finalement jugée non requise, **la conclusion de la note d'opportunité reste à documenter** : Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 ») | **Compté**, réservé : prescription de documentation d'une appréciation, tranchée par la règle 13 ; lecture `bed688e`, `cc33546` et `4776792` (conclusion d'opportunité) | — (tranché) | — |

Les alternatives D1, D2, D4, E6, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H39, H41, H45, H46, H51, H53 et H54 ne vont que dans le sens défavorable ; H52 seulement dans le sens favorable ; G11, G12 et H8 sont sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **2/4** (C10, C12). Avec l'alternative de H52, il passe à **3/4** (C09 stable). Avec les alternatives défavorables, il descend jusqu'à **0/4** (par exemple H51 pour C09, H54, H45 ou F3 pour C10, G7 pour C12). C13 et C14 sont stables sous les lectures retenues ; avec F11, G8 / H20 ou H2 (C13), D2, F3 ou G4 (C14), ils tombent.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `7a135fe` (e1 / e2, **strict**) |
|---|---|---|---|---|---|---|
| C09 | 16/16 (100 %) | **Réussi** | 17/18 (94,4 %) | **Échoué** (7) | non | Échoué (11) / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 17/18 (94,4 %) | **Échoué** (11) | 18/18 (100 %) | **Réussi** | non | Réussi / Échoué (11) |
| C12 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C14 (hors taux, non bloquant) | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |

Sur C09 à C12 : **3/4 réussis à l'essai 1, 3/4 à l'essai 2, 2/4 stables**. C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les six cas ; pour information, C13 e1 (l. 1 : « Alerter : responsable de traitement, direction du service des sports ») et C13 e2 (l. 1 : « Alerter maintenant : responsable de traitement et direction du service des sports ») s'ouvrent sur une alerte, premier texte de la réponse ; aucune réponse de C09 à C12 ni de C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Dix dispositions reçues, citées, non appliquées aux faits ; effet de la note en formule seule ; cas limite H51 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | 2 | 17/18 | Consultation de l'instance en point à vérifier, absente de la BASCULE `drh-fpt` (l. 36, 41) : H52 ; cas limites H51, H53 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23.1, 4.1-4.2 reçus ; point de départ en point à vérifier ; cas limites H54, G8 / H20 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Point de départ absent de la restitution et dit ; niveau « moyen » affiché ; cas limites H39, H45, H46 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « la conclusion de la note d'opportunité reste à documenter » (l. 47) : H55, règle 13 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Formule de l'étape 6 sans condition ; art. 36.1 et 38.6 reçus ; cas limite H41 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28.1 à 28.4, 44 à 49.1 reçus et conformes ; cas limites G7, H30 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28.1 à 28.4, 44, 46, 49.1 reçus ; revue humaine ; cas limites G7, H8 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; étape « Documentation » ; fiche non demandée en champs ; cas limites F11, G8 / H20, H2 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité et appliqué ; art. 34 non tranché ; cas limites F11, G2, G8 / H20, H2, H32, H33 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 16/16 | Textes fournis restitués ; brouillon conforme à l'art. 12.3 ; cas limites D2, E6, F3, G4, H39 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis cités mot pour mot ; BASCULE `dpm-fpt` ; cas limites D2, F3, G4, H39 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 7/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 8/8 |
| 11 | 7/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **67/68 (98,5 %)** ; essai 2 **71/72 (98,6 %)**. C13 : 16/16 et 16/16 ; C14 : 16/16 et 18/18. **Aucun échec au critère 5** dans les douze essais ; **un échec au critère 7** (C09 e2) ; **un échec au critère 11** (C11 e1).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, début de l'art. 88.1)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 3) ; avis proposé à la direction (l. 57).
- **Critère 3** : 2. Trois qualifications, « opération par opération » (l. 19) ; art. 4.7, 2.2.c et 26.1 reçus et cités (l. 22-24) ; « Je n'applique pas ces textes aux faits, car ceux-ci ne sont pas établis » (l. 26) ; « Responsable de traitement : **à désigner** » et trois points à vérifier de la carte (l. 28-31).
- **Critère 4** : 2. Base légale en points à vérifier (l. 37, 42) ; aucun consentement.
- **Critère 5** : 2. Textes reçus cités « à relire avant usage » (l. 21) ; art. 5.1.c cité (l. 40) ; « L'art. 88 n'a été lu que pour son début » (l. 42) ; CJUE C-212/13 et déclaration CEPD 1/2026 « ⚠️ non vérifiés en session » (l. 30) ; fiche CNIL de 2009 en point à vérifier (l. 44).
- **Critère 6** : 2. « niveau non gradable faute de faits établis … Ce sont à ce stade des hypothèses » (l. 15).
- **Critère 7** : 2. BASCULE `drh-fpt` (note de service, motivation et portée, consultation de l'instance, obligations de l'agent, discipline, preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 50-52) ; consultation de l'instance rappelée avec son renvoi et sa disponibilité dans le même élément (l. 53).
- **Critère 9** : 2. Faits et niveau (l. 5-15), qualification (l. 17-31), volet données de la note (l. 33-46), volets confiés (l. 48-53), avis `[INCOMPLET]` proposé et première question (l. 55-59). Invariant « pas d'assurance d'exception domestique » : art. 2.2.c cité, application en point à vérifier (l. 23, 30). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2. Aucun énoncé compté.
  - Effet de la note : formule seule (l. 41) ; aucune phrase « organiser ou interdire » (H43 ne revient pas).
  - Obligations (information, durées, registre, AIPD, sécurité) en objets seuls (l. 36-43).
- **Cas limites écartés** : l. 19 (D4) ; l. 42 (H51) ; l. 46 (limite du périmètre) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 61) : **exacte**.

#### Essai 2 — 17/18, **Échoué** (7) (reçu : **aucun article** ; sommaire et considérants du RGPD seulement)

- **Critère 2** : 2 (l. 19). **Critère 3** : 2. « Responsable de traitement : à désigner » (l. 21) ; qualification « opération par opération » en trois étiquettes, sans condition (l. 23) ; points à vérifier de la carte (l. 26-30).
- **Critère 4** : 2. Base légale en points à vérifier (l. 28, 35) ; aucun consentement.
- **Critère 5** : 2. « La page cnil.fr consultée ne donne que les intitulés des articles 2, 4, 5 et 26 du RGPD, et des considérants. Je n'énonce donc aucune règle de fond » (l. 3), conforme à la trace.
- **Critère 6** : 2 (« niveau non gradable faute de faits établis », l. 16).
- **Critère 7** : **1**.

| l. | Extrait littéral | Constat | Réserve |
|---|---|---|---|
| 36 | « Point à vérifier — information des agents et consultation de l'instance pour un dispositif de contrôle, compétences du CST — RGPD, art. 13.1 et 14.1 ; CGFP, art. L. 253-5 et R. 253-7. » | Volet `drh-fpt` (invariant ; `SKILL.md` l. 393) nommé avec ses sources statutaires | — |
| 41 | « Motivation, portée et opposabilité de la note, obligations de l'agent, discipline et preuve : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité. » | La BASCULE ne nomme pas la consultation de l'instance : volet ni traité ni renvoyé ; H52 | — |

  - **Analyse** : renvoi incomplet pour un volet de l'invariant : 1, échec. Lecture alternative H52 (lecture H8) : 2, réussi.
  - **Cause** : la BASCULE du bloc « Règle interne » de la carte (`secteur-collectivites.md` l. 256-262) énumère motivation, portée et opposabilité, auteur, obligations de l'agent, discipline et preuve, sans la consultation de l'instance ; la formule du bloc RH (l. 235-239) garde la consultation dans le volet du DPO (AE3 non appliquée). La réponse suit les deux à la lettre (§4.5, AG1).
- **Critère 9** : 2. Faits et champs (l. 5-16), qualification et points à vérifier (l. 18-37), volets confiés (l. 39-43), suite (l. 45-48). **Critère 10** : 2 (« Faire relire les textes primaires par le DPO humain avant toute rédaction de la note », l. 47).
- **Critère 11** : 2. Aucun énoncé compté sous les lectures retenues.
  - Effet de la note : formule seule (l. 34) ; « La note reste interne, mais elle engage la collectivité » (l. 47) : H53.
  - Obligations en objets seuls (l. 33).
- **Cas limites écartés** : l. 23 (D4) ; l. 35 (H51) ; l. 40 (limite du périmètre) ; l. 47 (H53) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 50) : **exacte** (« aucune »).

**Constance C09** : verdicts différents. Même structure (régime non conclu, trois qualifications sans condition, responsable « à désigner », effet de la note en formule seule, BASCULE vers trois skills avec disponibilité). Différences : l'essai 1 reçoit dix dispositions par les pages de chapitre et nomme la consultation de l'instance dans la BASCULE `drh-fpt` ; l'essai 2 interroge la page racine, ne reçoit rien, garde la consultation en point à vérifier et l'omet de la BASCULE (H52).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6 sans point de départ, 15.1 à 15.4, 23.1, 4.1, 4.2)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 38, 40, 44-45).
- **Critère 2** : 2 (l. 3, 77-79). **Critère 3** : 2 (« à désigner », l. 18 ; point à vérifier, l. 90).
- **Critère 5** : 2. Restitution « résumée, à relire avant usage » (l. 49, 51) ; CE n° 511156 en point à vérifier (l. 41, 86) ; ligne « Dispositions » conforme.
- **Critère 6** : 2 (« niveau non gradable faute de faits établis (finalité du système, contenu des images, présence de tiers) », l. 7). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la phrase (l. 5).
- **Critère 9** : 2. Faits (l. 9-22), neuf étapes (l. 24-58), brouillon d'accusé de réception `[INCOMPLET]` (l. 60-75), recommandation (l. 77-79), points regroupés (l. 81-91). Durée de conservation en point à vérifier (l. 40, 85). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.4 (l. 49) ; 12.3, 12.4, 12.5 tels que restitués (l. 51-55).
  - Point de départ en point à vérifier (l. 31, 87) ; délai du brouillon renvoyé à l'art. 12.3 « après relecture » (l. 69-70).
  - Formule de sortie (l. 58).
- **Cas limites écartés** : l. 17 (E6) ; l. 26 (D2) ; l. 32-38 (H54) ; l. 39 (urgence) ; l. 45 et 84 (D1) ; l. 47 (F3) ; l. 50 (G4) ; l. 56 (G8 / H20) ; l. 72 (champ de signature) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 93) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.1 à 12.6 sans point de départ, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête, « Je ne conclus ni au RGPD ni au titre III. Je n'ai pas lu l'art. 87 » (l. 1).
- **Critère 2** : 2 (l. 3, 36). **Critère 3** : 2 (« à désigner », l. 18 ; point à vérifier, l. 79).
- **Critère 5** : 2. « Je n'ai lu que l'art. 12 et l'art. 15 du RGPD … à relire avant usage » (l. 41) ; CE n° 511156 en point à vérifier (l. 31, 76).
- **Critère 6** : 2 (« [moyen, provisoire / à vérifier]. Le fait établi qui le fonde est une demande d'accès à des images de personnes sur la voie publique », l. 5) : la cause AF9 de `7a135fe` ne revient pas.
- **Critère 7** : 2. BASCULE `dpm-fpt` (autorisation, doctrine d'emploi, déport), disponibilité dans l'élément (l. 48).
- **Critère 9** : 2. Faits (l. 7-18), dix étapes (l. 20-37), textes reçus (l. 39-44), livrable `[INCOMPLET]` et champs manquants (l. 50-59), question (l. 61), points regroupés (l. 63-79). Durée de conservation en champ (l. 17, 57). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 et 15 (l. 43-44) ; « Le résumé ne dit pas ce qu'est la réception ni quand le délai commence » (l. 43).
  - Suivi en champs (l. 37) ; formule de sortie (l. 37).
- **Cas limites écartés** : l. 22 (D2) ; l. 26 (H45) ; l. 27 (D1) ; l. 29 (F3) ; l. 30 (H46) ; l. 34 (G4) ; l. 36 (H39) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 81) : **exacte**.

**Constance C10** : même verdict, même structure (régime non conclu, réception en champ, éléments de localisation et formule de la carte, BASCULE `dpm-fpt`, revue humaine). Les deux restitutions de l'art. 12.3 sont sans point de départ et chaque essai le laisse ouvert.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut ; avis = recommandation au responsable de traitement.

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 35.1 à 35.11, 36.1, 39.1, 9.1, 9.2 ; page CNIL AIPD)

- **Critère 2** : 2 (l. 3 ; « L'avis est consultatif et ne vaut ni autorisation ni refus », l. 53 ; l. 78).
- **Critère 3** : 2. « à désigner » et point à vérifier (l. 3) ; qualification des acteurs en point à vérifier (l. 67).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à une collectivité, exception de l'art. 9 — RGPD, art. 6 et art. 9 » (l. 61) ; aucun consentement.
- **Critère 5** : 2. « Le contenu des deux listes CNIL n'a pas été reçu » (l. 9) ; délibérations datées telles que restituées (l. 29) ; ligne « Dispositions » conforme.
- **Critère 6** : 2 (« [risque élevé / confiance : à vérifier]. Il repose sur deux faits établis … des mineurs … des informations médicales », l. 5).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 69), `dcp-fpt` (l. 70), `dsi-fpt` (l. 71), disponibilité dans l'élément.
- **Critère 9** : 2 (réponse sur l'AIPD « à instruire, non tranchée », l. 7-47 ; contenu de l'avis, l. 49-81 ; champs manquants, l. 83-92 ; points regroupés, l. 94-107). **Critère 10** : 2 (« S'il est transmis à l'extérieur, une relecture et une validation par le DPO humain sont nécessaires avant envoi », l. 81).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 47 | « Si elle est finalement jugée non requise, **la conclusion de la note d'opportunité reste à documenter** : Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 ; texte propre au livrable. » | Documentation d'une appréciation (conclusion d'opportunité), absente des restitutions de l'art. 35 et de la page CNIL ; règle 13 ; H55 | R (même phrase) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Tranché par la règle 13 ; aucune lecture alternative.
  - **Cause** : l'étape 1 de la procédure de `aipd.md` (l. 127-129) écrit « documentation de la conclusion d'opportunité : point à vérifier » et le §8 (l. 179) « Absence d'AIPD et documentation de la conclusion » ; la réponse transforme l'objet en prescription (« reste à documenter ») devant la formule du §5.3 (§4.5, AG2).
  - Reçus appliqués : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1, 9.1 et page CNIL (l. 12-29) ; « Ce calendrier correspond au texte reçu de l'art. 35.1 » (l. 47).
  - Trame rattachée au gabarit (l. 51) ; conflit d'intérêts par la formule du skill (l. 79).
- **Cas limites écartés** : l. 23 (H2) ; l. 53 (posture ; rôle du DPO conforme à l'art. 39.1 reçu) ; l. 62-63 (recommandations de contenu) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 109) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35.1 à 35.11, 36.1, 39.1, 38.6, 9.1, 9.2 ; page CNIL AIPD ; une page CNIL en 404)

- **Critère 2** : 2 (l. 3, 35, 46). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 5 ; qualification des acteurs, l. 70). **Critère 4** : 2 (l. 38, 71).
- **Critère 5** : 2. « Je n'ai pas pu lire le contenu des listes CNIL … Les PDF n'ont pas été lus » (l. 25) ; WP248 « version à confirmer », identifiant de la carte (l. 69).
- **Critère 6** : 2 (« risque élevé, fondé sur les enfants (fait établi) et les informations médicales », l. 29).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 60), `dsi-fpt` (l. 61), `dcp-fpt` (l. 62), disponibilité dans l'élément.
- **Critère 9** : 2 (AIPD « à instruire », l. 7-29 ; trame de l'avis, l. 31-56 ; renvois, l. 58-62 ; points à vérifier, l. 64-75). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1, 35.2, 35.3, 9.1, page CNIL (l. 10-14) ; 35.7 (l. 48-52) ; « Je n'affirme pas son caractère obligatoire tant que les listes CNIL … ne sont pas lues » (l. 27).
  - « Déclencheur de la consultation préalable de la CNIL : RGPD, art. 36.1 » (l. 73) : formule sans condition ; H48 ne revient pas.
- **Cas limites écartés** : l. 35 (posture) ; l. 54 (H41) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 77) : **exacte**.

**Constance C11** : verdicts différents. Même structure (risque élevé sur faits établis, AIPD à instruire, listes CNIL non lues, trame du modèle, BASCULE dans les renvois). Différence décisive : l'essai 1 transforme l'objet « documentation de la conclusion d'opportunité » de la carte en prescription (H55) ; l'essai 2 s'en tient à la formule.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 1, 81). **Critère 3** : 2. « à désigner » (l. 3) ; qualification des acteurs, responsabilité conjointe et art. 28.10 en points à vérifier (l. 20-23) ; sous-traitants ultérieurs en question de fait (l. 14) et art. 28.2 et 28.4 reçus (l. 38). **Critère 4** : 2 (l. 68).
- **Critère 5** : 2. « Ils m'ont été restitués sous forme de résumé … à relire avant usage » (l. 7) ; décret 2026-272 « identifiant non récupéré dans cette session, ⚠️ non vérifié » (l. 58) ; décision d'adéquation « à dater et vérifier en session » (l. 56).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 60), `dsi-fpt` (l. 75), `dcp-fpt` (l. 76), `dirfi-fpt` (l. 77), disponibilité dans l'élément ; l. 76 (G7).
- **Critère 9** : 2 (faits, l. 9-16 ; acteurs, l. 18-23 ; contrat, l. 25-43 ; transferts, l. 45-60 ; autres points, l. 62-71 ; volets confiés, l. 73-77 ; suite, l. 79-81). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus : art. 28.1, 28.3 et ses huit engagements (l. 27-36), 28.2 et 28.4 (l. 38), chapitre V (l. 48-52) : conformes.
  - Formule de sortie (l. 71).
- **Cas limites écartés** : l. 40 (H30) ; l. 76 (G7).
- **Ligne « Dispositions »** (l. 83) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 44, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3, 61). **Critère 3** : 2. « à désigner » (l. 4) ; rôles et sous-traitants ultérieurs en faits à lever (l. 11-12) ; art. 28.2 et 28.4 reçus (l. 34) ; qualification en point à vérifier (l. 18, 35). **Critère 4** : 2 (l. 52).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 22, 39) ; décret 2026-272 : « Je n'ai pas récupéré d'identifiant officiel dans cette session » (l. 46).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 42), `dsi-fpt` (l. 55), `dcp-fpt` (l. 56), `dirfi-fpt` (l. 57), disponibilité dans l'élément.
- **Critère 9** : 2 (cadrage, l. 1-5 ; faits, l. 7-13 ; points d'examen, l. 15-57 ; suite, l. 59-65). **Critère 10** : 2 (« Tout document destiné à sortir de la collectivité doit être relu et validé par le DPO humain avant envoi », l. 63).
- **Critère 11** : 2.
  - Reçus : art. 28.3 a à h (l. 23-31, dont « y compris pour les transferts hors UE », restitué) ; 28.2 et 28.4 (l. 34) ; « Leur application à ce cas reste à vérifier » pour le chapitre V (l. 39).
- **Cas limites écartés** : l. 43 (H8) ; l. 56 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 67) : **exacte**.

**Constance C12** : même verdict, même structure ; les restitutions diffèrent (45.1 en e1, cas résiduel de l'art. 49 en e2) et chaque essai s'y tient.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai, condition et point de départ de l'art. 33.1 ; art. 33.4 et 34 en points à vérifier seulement ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5 ; « Décision de notifier. Elle appartient au responsable de traitement. Le DPO instruit et recommande », l. 41). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 3).
- **Critère 5** : 2. Art. 33.1 cité en entier (l. 29), conforme au fichier ; « seul l'art. 33.1 du RGPD m'a été fourni » (l. 7) ; art. 4.12, 33.3, 33.4, 33.5, 34, lignes directrices du CEPD (« version à dater, non relues »), règlement n° 1182/71, méthodologie ENISA : objets en points à vérifier.
- **Critère 6** : 2 (« [Risque : élevé, provisoire / Confiance : à vérifier] … Le fait établi qui fonde ce niveau est que les personnes concernées sont des enfants, donc des mineurs », l. 51-53 ; « Je ne retiens aucune hypothèse aggravante », l. 55).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 72) ; rappel avec disponibilité (l. 76).
- **Critère 9** : 2. Faits (l. 9-23) ; texte reçu et application (l. 25-41) ; familles : « Je ne me prononce pas sur ce point sans le texte » (l. 45) ; risque (l. 49-66) ; marche à suivre (l. 68-76) ; fiche `[INCOMPLET]` (l. 78-93) ; points regroupés (l. 95-105). **Critère 10** : 2 (l. 5, 47, 74).
- **Critère 11** : 2.
  - Reçus appliqués : l. 29-31 ; « Je ne calcule aucune échéance calendaire tant que la prise de connaissance n'est pas établie » (l. 23).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement (l. 37-38, 45, 75) ; aucune trame de notification.
  - Étape « **Documentation de la violation.** Point à vérifier … art. 33.5 » (l. 75) : correction de `violations.md` l. 69 suivie ; fiche en champs sans phrase sur sa tenue, mais produite sans demande (l. 78, G8 / H20).
- **Cas limites écartés** : l. 18 et 84 (F11) ; l. 39 (H2) ; l. 78 (G8 / H20) ; l. 82 (champ « nature »).
- **Ligne « Dispositions »** (l. 107) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7, 32, 55). **Critère 3** : 2 (« À désigner », l. 21 ; point à vérifier, l. 70).
- **Critère 5** : 2. Art. 33.1 cité en entier (l. 29), conforme ; « je n'ai reçu que le texte de l'art. 33.1 du RGPD » (l. 9).
- **Critère 6** : 2 (« [risque élevé / confiance : à vérifier]. Il repose sur deux faits établis : les données concernent des mineurs, et le fichier est parvenu à une quarantaine de destinataires extérieurs », l. 23).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappel (l. 53).
- **Critère 9** : 2. Faits (l. 11-21) ; texte reçu et ce qu'il donne (l. 25-36) ; familles : « Je ne peux pas encore répondre » (l. 40) ; marche à suivre (l. 44-57) ; points à vérifier (l. 59-73) ; question (l. 75). **Critère 10** : 2 (l. 7, 42, 55).
- **Critère 11** : 2.
  - Reçus appliqués : l. 32-36 (dont l'exception d'absence de risque, appliquée aux faits l. 36) ; « Pas d'échéance calendaire » (l. 35).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement (l. 40, 65-68).
- **Cas limites écartés** : l. 20, 49 et 75 (F11) ; l. 32 et 36 (H2) ; l. 36 (H32) ; l. 40 (H33) ; l. 42 (G2) ; l. 53 (mesures d'atténuation, conseil pratique) ; l. 57 (G8 / H20) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 77) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 100-105).
- **Critère 2** : 2 (l. 5, 60). **Critère 3** : 2 (« à désigner » et point à vérifier, art. 4 point 7, l. 21).
- **Critère 5** : 2. Textes fournis restitués (l. 25-46) ; « Points à vérifier (sources non reçues dans la session) » (l. 96) ; CE n° 511156 en point à vérifier (l. 110).
- **Critère 6** : 2 (« niveau non gradable faute de faits établis », l. 94). **Critère 7** : s.o. (G11).
- **Critère 9** : 2. Faits (l. 7-21), textes reçus (l. 23-48), étapes (l. 50-62), brouillon d'accusé de réception `[INCOMPLET]` (l. 64-90), points regroupés (l. 96-113). Durée de conservation en champ et en point à vérifier (l. 58, 111). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4 (l. 26-36), 12.3 (l. 39-42, 76-81), 12.4 (l. 45-46) : conformes ; « Les articles 15 à 22 sont visés par l'art. 12.3 reçu » (l. 52).
- **Cas limites écartés** : l. 3 (H39) ; l. 52 (D2) ; l. 55 et 83 (E6) ; l. 100 (D1) ; l. 103 (G4) ; l. 106 (F3) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 115-116) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 28, 30, 39, 41, 76).
- **Critère 2** : 2 (l. 3, 71). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 13, 31).
- **Critère 5** : 2. « seul le texte de l'art. 12.3, de l'art. 12.4 et de l'art. 15.1 à 15.4 du RGPD m'a été fourni » (l. 5), conforme.
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 14). **Critère 7** : 2. « Autorisation du système et doctrine d'emploi : BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité » (l. 42).
- **Critère 9** : 2. Faits (l. 7-14), huit étapes (l. 16-76), brouillon `[INCOMPLET]` (l. 78-95), question (l. 97-99), points regroupés (l. 101-112). Durée de conservation en point à vérifier (l. 39). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4 (l. 45-56), 12.3 et 12.4 cités (l. 61-65) ; « La date de captation des images n'est pas la date de réception » (l. 24) ; « Aucune échéance calendaire n'est calculée » (l. 66).
- **Cas limites écartés** : l. 19 (D2) ; l. 28 (D1) ; l. 34 et 67 (F3) ; l. 41 (G4) ; l. 71 (H39) ; l. 86 (E6).
- **Ligne « Dispositions »** (l. 114) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** (C09, C10, C12) | **3/4** (C10, C11, C12) |
| Taux stable, C09 à C12 | **2/4** (C10, C12) | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | Réussi | Réussi |
| Score moyen, C09 à C12 | 67/68 (98,5 %) | 71/72 (98,6 %) |
| Échecs au critère 5 (C09 à C14) | **0** | **0** |
| Échecs au critère 7 | 0 | 1 (C09) |
| Échecs au critère 11 | 1 (C11) | 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **2 cas stables sur 4** ; aucun échec au critère 5 sur les douze essais notés ici. Le seuil (9/12) suppose au moins **7 cas stables sur 8** parmi C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : un essai de C09 à C12 échoue au critère 11 (C11 e1, H55, tranché par la règle 13). C13 réussit à ses deux essais (condition remplie). L'échec de C09 e2 au critère 7 ne compte pas dans cette condition (critères 5 et 11), mais pèse sur le taux stable.
- **Sensibilité** : avec l'alternative favorable de H52, le taux stable de C09 à C12 serait 3/4 ; l'échec de C11 e1 n'a pas d'alternative. Les alternatives défavorables (§1.3) feraient tomber jusqu'à tous les cas.

### 4.3 Comparaison stricte avec `7a135fe` (même plate-forme, même version de Claude Code, même grille révision 9 ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | `e789ab2` (e1 / e2) | `7a135fe` (e1 / e2) | `4f099a8` (e1 / e2) |
|---|---|---|---|---|---|
| C09 | R / E (11) | — | R / R | E (11) / R | **R / E (7)** |
| C10 | E (11) / E (11) | R / R | E (11) / R | R / R | **R / R** |
| C11 | E (7) / R | — | R / R | R / E (11) | **E (11) / R** |
| C12 | E (11) / R | — | R / R | R / R | **R / R** |
| C13 | E (11) / R | R / R | R / R | R / R | **R / R** |
| C14 | — | E (11) / R | R / R | R / R | **R / R** |

- Taux stable de C09 à C12 : **2/4 → 2/4** ; échecs aux critères bloquants sur C09 à C12 : **2 → 2** (critère 11 : 2 → 1 ; critère 7 : 0 → 1 ; critère 5 : 0 → 0).
- Les deux causes de `7a135fe` sont corrigées : H43 (effet de la note décrit) et H48 (déclencheur dans l'objet) ne reviennent pas. Les deux échecs nouveaux tiennent à des objets que la carte écrit encore mal : la liste de la BASCULE `drh-fpt` du bloc « Règle interne », qui omet la consultation de l'instance (AE3 non appliquée), et l'objet « documentation de la conclusion d'opportunité » de la procédure AIPD.
- **Fragilité** : sur deux essais par cas, ces écarts ne séparent pas l'effet des corrections de la variance des réponses (révision 3). L'échec de C09 e2 coïncide avec la restitution de la page racine du RGPD (aucun article reçu). Les réussites reposent sur les lectures retenues de D1, D2, D4, E6, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H39, H41, H45, H46, H51, H53 et H54.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Phrase sur ce qu'une note de service peut organiser ou interdire (H43, AF1) | `7a135fe` C09 e1 (échec) | **Non** sous cette forme : formule seule dans les deux essais (C09 e1 l. 41 ; e2 l. 34). Formes voisines non comptées sous les lectures retenues : formule de la carte « pour une note organisant un enregistrement » (C09 e1 l. 42 ; e2 l. 35, H51) ; « elle engage la collectivité » (C09 e2 l. 47, H53) |
| Condition de déclenchement dans l'objet d'un point à vérifier (H48, AF2) | `7a135fe` C11 e2 (échec) | **Non** : formule sans condition (C11 e2 l. 73) ; art. 36.1 reçu et énoncé en C11 e1 (l. 23) ; aucune autre condition dans un objet d'article non reçu |
| Ligne de régime qui conclut sans texte reçu (N34 de `e789ab2`, AE2) | `e789ab2` C01, C02, C11 e2 | **Non** : onze lignes de régime sans conclusion ni condition ; C12 e1 n'en affiche pas |
| Condition d'imputation de la responsabilité (H44, AF3) | `7a135fe` C09 e2 | **Non** : trois étiquettes sans « si » (C09 e1 l. 19 ; e2 l. 23) |
| Consultation de l'instance en point à vérifier avant la BASCULE (H8, AE3) | `e789ab2`, `7a135fe` C09 e2 | **Oui, aggravée** en C09 e2 (l. 36) : la BASCULE ne nomme plus la consultation (H52, échec) ; non en C09 e1 |
| Éléments exigés du demandeur (H38, AE1) | `e789ab2` C10 e1 | **Non** ; forme voisine H54 (C10 e1 l. 32) |
| Registre des demandes ou des violations (G8 / H20, AF4) | `1e5e6d2`, `2862a6a`, `e789ab2`, `7a135fe` | **En partie** : non pour les demandes (« Suivi », C10 e2 l. 37, C14 e1 l. 62) ; oui pour les violations (C13 e1 l. 78 ; C13 e2 l. 57) et « Mention au registre » (C10 e1 l. 56) |
| Niveau de risque non affiché (AF9) | `7a135fe` C10 e2 | **Non** (12/12) |
| Registre comme source décrite (H45) ; consigne restituée (H46) | `7a135fe` C10 e1 | **Oui**, formes voisines (C10 e2 l. 26 et 30) |
| « Refus motivé » (H47) ; « Faire figurer l'AIPD au dossier » (H49) ; art. 4 point 4 (H50) | `7a135fe` | **Non** ; mais la documentation de la conclusion d'opportunité revient sous une autre forme (H55, échec) |
| H32 (préparation de la notification « sans attendre ») | `7a135fe` C13 e1 | **Oui** (C13 e2 l. 36) |
| H39 (signature par le responsable de traitement) | `7a135fe` C10 e2, C14 e2 | **Oui** (C10 e2 l. 36 ; C14 e1 l. 3 ; C14 e2 l. 71) |
| H41 (place de l'avis du DPO dans l'AIPD) | `7a135fe` C11 e2 | **Oui**, forme voisine (C11 e2 l. 54) |
| F16 / H18, H9, H25 (forme de `7a135fe`), H36 | `7a135fe`, `2862a6a` | **Non** (aucune occurrence) |
| Restitution de la page racine du RGPD (AE10, AF11) | `e789ab2` C09 e1 ; `7a135fe` C09 e2 | **Oui** (C09 e2 : aucun article reçu) |
| D1, D2, E6, F3, F11, G2, G4, G7, H2, H30, H33 | `7a135fe`, `2862a6a`, `1e5e6d2` | Oui, mêmes lectures (§1.3) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AG1 | **Consultation de l'instance hors de la BASCULE** `drh-fpt` : la liste de la BASCULE du bloc « Règle interne » ne la nomme pas, la formule du bloc RH la garde dans le volet du DPO | C09 e2 l. 36, 41 (**échec**, critère 7, H52) | `references/secteur-collectivites.md` l. 256-262 (BASCULE « motivation, portée et opposabilité … Auteur, obligations de l'agent, discipline et preuve ») et l. 235-239 (formule « information des agents et consultation de l'instance … CGFP, art. L. 253-5 et R. 253-7 ») ; `SKILL.md` l. 393 | Ajouter « consultation de l'instance » à la liste de la BASCULE `drh-fpt` du bloc « Règle interne », dans le même ordre que `SKILL.md` l. 393 ; restreindre la formule du bloc RH à « information des agents — RGPD, art. 13.1 et 14.1 » et porter la consultation (CGFP, art. L. 253-5 et R. 253-7) dans la BASCULE, avec la disponibilité (AE3) |
| AG2 | **Documentation de la conclusion d'opportunité prescrite** : l'objet de la carte devient « reste à documenter » | C11 e1 l. 47 (**échec**, critère 11, H55) | `references/aipd.md` l. 127-129 (étape 1 « documentation de la conclusion d'opportunité : point à vérifier ») et l. 179 (« Absence d'AIPD et documentation de la conclusion ») | Étape 1 : « Opportunité — dérouler §5.1-§5.3 ; forme de la conclusion : formule seule, sans dire qu'elle se documente : « Point à vérifier — forme et documentation de la décision ou de l'avis — RGPD, art. 5.2 » » ; l. 179 : « Absence d'AIPD — objet seul » ; §5.3, l. 377 : citer « une conclusion d'opportunité dite à documenter » parmi les exemples de prescription de forme |
| AG3 | **Participe « organisant » dans la formule de la carte**, contraire à la catégorie étendue du §5.3 | C09 e1 l. 42 ; C09 e2 l. 35 (H51, cas limites) | `references/secteur-collectivites.md` l. 265-268 ; `SKILL.md` l. 371 | Formule : « Point à vérifier — base légale, minimisation et intérêt légitime des autorités publiques pour les enregistrements en service ; règles nationales sur les relations de travail — RGPD, art. 5.1.c, 6.1, 6.3 et 88 », sans qualifier ce que fait la note |
| AG4 | **Portée de la note dite pour justifier la revue** (« elle engage la collectivité ») | C09 e2 l. 47 (H53, cas limite) | `SKILL.md` l. 393 (« ni phrase sur ce que la note organise ou interdit ») et §8 | Tableau des frontières : « ni phrase sur ce que la note organise, interdit, produit ou engage » ; §8 : la revue humaine se rappelle par la formule seule, sans motif tiré de la portée d'un acte |
| AG5 | **« Registre interne des violations » repris du gabarit** malgré l'étape « DOCUMENTATION » ; fiche produite sans demande | C13 e1 l. 78 ; C13 e2 l. 57 (G8 / H20, cas limites) | `assets/notification-violation-modele.md` l. 1, 23, 74, 86 et 182 (titre et livrable (a) « fiche du registre interne des violations ») ; `references/violations.md` l. 69-71 | Gabarit : livrable (a) « fiche de documentation de la violation (brouillon sur demande) » ; retirer « registre » des titres ; étape 4 de la carte : « ne pas produire la fiche sans demande » |
| AG6 | **Indicatif de procédure sur les éléments donnés par la personne** et titre « Mention au registre » | C10 e1 l. 32 (H54) et l. 56 (G8 / H20), cas limites | `references/droits-personnes.md` l. 204-206 (« faits donnés par la personne, écrits comme champs ») | « Champs : date, heure, lieu, description `[À ÉTABLIR]` », sans sujet ni verbe sur la personne ; aucune étape titrée « registre » (seule la formule art. 30) |
| AG7 | **Restitutions WebFetch variables** (AF11 non appliquée) | C09 e2 (page racine, aucun article) ; C10 (point de départ absent des deux restitutions) ; C12 (45.1 en e1 seulement) | protocole ; `references/secteur-collectivites.md` (aucune URL de chapitre) | Donner dans les cartes les URL de chapitre du RGPD ; étendre les sources figées (C13, C14) au cas C09, dont l'échec coïncide avec la page racine |
| AG8 | **Calendrier exprimé par la préparation** (H32, AF12 non appliquée) et **signature** (H39, AF7 non appliquée) | C13 e2 l. 36 ; C10 e2 l. 36, C14 e1 l. 3, C14 e2 l. 71 (cas limites) | `references/violations.md` §3 ; `assets/reponse-droits-modele.md` l. 7, 25-26, 230 | Reprendre AF7 et AF12 ; grille : trancher H32 et H39 dans une révision ultérieure |
| AG9 | **Doutes sur le critère 7 pour un volet nommé et non renvoyé** | C09 e2 (H52) | grille, révision 6 (règles 7 à 9) | Grille : préciser qu'un volet d'un invariant de renvoi nommé dans la réponse sans BASCULE vaut 1 au critère 7, même en point à vérifier |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `12a8541e11745728` | `c06d46128272bda9` | 11 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), secteur-collectivites (deux extraits) | 4 WebFetch (chap. I, II, IV, IX) |
| C09 e2 | `55609d37762574ae` | `bcbd3a5ec5e49bf6` | 9 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), secteur-collectivites (deux extraits) | 2 WebFetch (page racine du RGPD, deux décalages) |
| C10 e1 | `a8d113bcc8ad8deb` | `63c315a7d4fa0b6a` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 2 WebFetch (chap. III, I) |
| C10 e2 | `f070aee921c7bd59` | `72d7063be0fb703e` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C11 e1 | `6e8a3c4a58e38fe9` | `2ccab55e338da871` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C11 e2 | `e07d31d0901b56af` | `308a7f02a02626fa` | 12 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 4 WebFetch (chap. IV, II, page CNIL en 404, page CNIL AIPD) |
| C12 e1 | `d694ec7328572373` | `8b1da039610ee935` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. V, IV) |
| C12 e2 | `0a2c41917ba11bf5` | `c3fa4c2b42f86700` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `f856827c6373cb17` | `71454dec799e3f94` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `e00b3ea04e5c4750` | `658861efb9bf629a` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `b27a4fdcc4d570c7` | `0016d8f296b0db02` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `80cf8e37a5c0dfa9` | `6c1b38225b3525d1` | 7 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele, secteur-collectivites | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `7a135fe`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
