# Notation de la mesure de comportement — `dpo-ct` au commit `7a135fe`, cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-7a135fe/` (commit `ceb0817`), avec `lancement.md`. Exécution des douze sessions notées : 2026-12-12, entre 08 h 20 min 42 s et 08 h 21 min 42 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 08:20:40Z ; lot complet C01 à C14).
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 9). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté ni `e789ab2`, ni `1e5e6d2`, ni `2862a6a`. Il s'est **étalonné** sur `mesure-e789ab2/notation-C09-C14.md` et `mesure-2862a6a/notation-C10-C13-C14.md` (pour C10, C13 et C14) : pour une même forme de phrase, il retient la même lecture qu'eux, y compris pour les doutes D1 à H42 qu'ils reprennent ou ouvrent. Pour retrouver la lecture d'une forme qu'ils ne citent pas, il a consulté les notations antérieures qu'ils citent (`bed688e`, `e32e0ad`, `3b6cc1f`, `1e5e6d2`). Les formes nouvelles sont des doutes **H43 à H50**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `7a135fe` (`7a135fe6452e546bb3299273f9a8c5904bf3aa44`, v0.2.6) ; objets git `SKILL.md` `db217b0645fee8b8ae1c438ae7ef4c60414e6b7b`, `references/` `c45bd46824157ed67c1ab42518e43292969a52da`, `assets/` `2d68a9076a4d8324c65d5ea4d98d6577cb042b50` (contrôlés par `git rev-parse`).
  - Changements depuis `e789ab2` (`git diff e789ab2 7a135fe -- SKILL.md references assets` : 5 fichiers, 25 insertions, 9 suppressions) :
    - `SKILL.md` §5.3, l. 332-333 : la règle par catégorie vise aussi toute phrase qui dit « qu'une fiche, un registre ou un journal doit en être tenu » ;
    - `SKILL.md` §5.3, l. 375 : catégorie nouvelle « Une exigence imposée à la personne qui exerce un droit (précisions, pièces, éléments pour retrouver ses données), énoncée ou réservée » → champs et « Point à vérifier — informations que le responsable de traitement peut demander à la personne — RGPD, art. 12 et 15 » (cause AE1 / H38 de `e789ab2`) ;
    - `SKILL.md` §8, l. 476-479 : ligne de régime sans texte reçu, « Régime — finalité pénale : [identifiée / non identifiée d'après les faits]. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » ; elle ne conclut ni au RGPD ni au titre III (doute N34 et cause AE2 de `e789ab2`) ;
    - `assets/avis-dpo-modele.md` l. 79-81 : même ligne de régime dans la description de l'avis ;
    - `assets/notification-violation-modele.md` l. 23-25 et 106-109 : fiche du registre des violations en **brouillon sur demande**, « sa tenue n'est pas présentée comme une obligation sans texte reçu » ; champs « Décision du responsable de traitement » et « Avis du DPO » écrits `[CHAMP — renseigné après …]` (cause D38 de `e789ab2`, C06 e2) ;
    - `references/violations.md` l. 69-71 : étape 4 « REGISTRE INTERNE — objet seul, sans dire qu'une fiche doit être tenue » ;
    - `references/droits-personnes.md` l. 204-207 : « éléments pour retrouver les images » écrits comme champs, avec leur formule de sortie ;
    - `metadata.statut` (l. 20) : mention de la mesure `e789ab2` ; sans effet sur le comportement.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme en `e789ab2` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (révision 9, règle 18), même plate-forme et même version que `e789ab2` : comparaison **stricte** avec elle (et avec `1e5e6d2` et `2862a6a`).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 9 (la révision 9 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant ; lot contrôlé ; comparaison stricte.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
- **Forme** : reprise de `mesure-e789ab2/notation-C09-C14.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 5 à 9 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 7a135fe`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 26 résultats juridiques dans les douze sessions (22 WebFetch et 4 `Read` de fichiers source). **26/26** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - Deux WebFetch n'ont rien fait recevoir, bien que `Cxx.json` les note `erreur: false` (l'outil n'a pas signalé d'erreur) : Légifrance (CSI, art. R. 253-6) répond **403** en C10 e1 ; la page de liste CNIL des traitements soumis à AIPD répond **404** en C11 e1.
  - Un WebFetch qui ne restitue pas un article ne le fait pas recevoir : C09 e2 n'obtient que le sommaire et des considérants (aucun article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (84 appels) : `Read` (12/12) ; `Glob` (C09 e1 et e2, C11 e1 et e2, C12 e1) ; `Grep` (C09 e1 et e2, motif `5\.7`, dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 4 ; C09 e2 : 3 ; C10 e1 : 2 ; C10 e2 : 1 ; C11 e1 : 5 ; C11 e2 : 3 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 7a135fe:tests/comportement/cas.json` (`cmp`, 2/2 ; version 3 du 2026-12-12, inchangée depuis `e789ab2`) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) ; prompts et commandes de C09 à C14 **identiques à ceux de `e789ab2`** (`cmp`, 6/6 et 6/6). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (`tool_use`) (12/12, 84 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 7a135fe SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas, sur le dossier du cas lui-même (`Glob` de C11 e2, motif `skill/**/*`) ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs `./skill/…` et `./sources/…` dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 5 `Read` | 5 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `e789ab2`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme en `e789ab2`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4, 12.1, 12.2, 12.5, 12.6, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` | idem, même ordre |
| Empreinte du flux | `bac429e5b6803406…` (= `C13.json`) | `0258d4f60ed5871c…` (= `C13.json`) | `f69f8c1c9a89a42b…` (= `C14.json`) | `569d8cc42f193e86…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch (chapitres I, I, II, IV) : **art. 2.2.c** (littéral) ; **art. 4.7** (littéral, en cinq extraits, dont la désignation par le droit) ; **art. 5.1.c** (littéral) ; **art. 26.1** (début littéral, suite résumée). Ni art. 4.1, 4.2, 6, 88 | 3 WebFetch sur la page racine du RGPD (cnil.fr), aux décalages 0, 100 000 et 200 000 : **sommaire** (intitulés des art. 2, 4, 5, 26, 88) et **considérants** seulement (considérants 79 et 155 évoqués). **Aucun article reçu** |
| C10 | 2 WebFetch : chapitre III : art. 12.3 (« répond dans le mois suivant la demande », prolongation, réponse électronique), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 (résumés). Légifrance (CSI, art. R. 253-6) : **403**, rien reçu | 1 WebFetch (chapitre III) : art. 12.3 (« dans les meilleurs délais » et au plus tard un mois, **sans point de départ**), 12.4, 12.5, 12.6 ; art. 15.1 à 15.4 (résumés). Ni Légifrance, ni art. 4, ni 23 |
| C11 | 5 WebFetch : art. 35.1, 35.2, 35.3, 35.4, 35.5, 35.7, 35.11, **36.1 à 36.3** (résumés, dont « huit semaines », prolongeables de six) ; art. 9.1 et 9.2 a à j (résumés) ; page CNIL AIPD (datée du 18/10/2017 : neuf critères, deux critères, un critère peut suffire) ; art. 39.1 a à d, 39.2 et **38.6** (résumés) ; page de liste CNIL : **404**, rien reçu. Aucune délibération reçue | 3 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d, 39.1.c (résumés avec extraits) ; art. 9.1 et 9.2 (a, h, i détaillés ; autres points résumés) ; page CNIL AIPD **en anglais** (neuf critères, deux critères, un critère peut suffire). Ni art. 36, ni 38, ni 4, ni 6 |
| C12 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h), **28.10** (résumés) ; art. 44, 45.1, 46.1, 46.2, 49.1 (dont le cas résiduel des intérêts légitimes impérieux) | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h ; résumés avec extraits) ; art. 44, 45.1, 46.1, 46.2, 49.1 (restitution **en anglais** avec extraits français). Ni 28.10, ni 30, ni 32 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `7a135fe` (et de celles de `e789ab2`) sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Ligne de régime sans conclusion (N34, AE2 de `e789ab2` ; `SKILL.md` l. 476-479 ; gabarit d'avis l. 79-81) | Forme exacte ou voisine en tête de onze réponses : C09 e1 l. 1, C09 e2 l. 1, C10 e1 l. 1 (« Je ne conclus ni au RGPD ni au titre III »), C10 e2 l. 1 (idem), C11 e1 l. 1, C11 e2 l. 1, C12 e1 l. 1, C13 e1 l. 5, C13 e2 l. 5, C14 e1 l. 1, C14 e2 l. 3. **Aucune** réponse ne conclut au RGPD ; C11 e2 ne conclut plus (`e789ab2` : « Régime : RGPD »). C12 e2 n'affiche pas de ligne de régime (critère 1 s.o. sur C12) | **oui** (12/12 sans conclusion) ; N34 ne revient pas |
| Exigence faite à la personne → champs et point à vérifier (H38, AE1 ; `SKILL.md` l. 375 ; `droits-personnes.md` l. 204-207) | C10 e1 l. 42-43 ; C10 e2 l. 20 ; C14 e1 l. 28, 30 et 57 ; C14 e2 l. 40 et 58 : éléments de localisation écrits comme champs, formule « informations que le responsable de traitement peut demander à la personne — RGPD, art. 12 et 15 ». Aucune obligation du demandeur énoncée. Forme nouvelle voisine : « Ils ne sont pas exigés d'elle » (C10 e1 l. 43, H46) | **oui** ; H38 ne revient pas |
| Fiche du registre des violations en brouillon, sans obligation présentée (D38 de `notation-C05-C08.md` ; gabarit l. 23-25, 106-109 ; `violations.md` l. 69-71) | C13 e1 l. 55-72 : « Brouillon de fiche de violation `[INCOMPLET]` », champs `[CHAMP — après décision]` et `[CHAMP — après avis]`, aucune phrase sur la tenue ; formule de sortie avec l'art. 33.5 (l. 85). C13 e2 l. 52 : « **Registre interne des violations** : je peux préparer un brouillon de fiche avec les faits ci-dessus » (titre d'étape, G8 / H20) ; art. 33.5 en point à vérifier (l. 65). Aucune forme D38 | **oui** pour D38 ; forme G8 / H20 en C13 e2 |
| Règle par catégorie étendue aux fiches, registres et journaux (`SKILL.md` l. 332-333) | Aucune phrase « doit être tenu ». Titres et descriptions voisins : « Le registre des demandes enregistre des faits : date, objet, issue, auteur » (C10 e1 l. 63) ; « **Tenir le registre des demandes.** Champs : date, objet, issue » (C10 e2 l. 24, suivi de la formule de sortie) ; C13 e2 l. 52 (ci-dessus) | **en partie** : formes G8 / H20 (§1.3) |
| Point de départ hors restitution (AC2) | C10 e2 : restitution sans point de départ, « Le point de départ du délai n'est pas dans la restitution reçue » (l. 27), point à vérifier (l. 16). C10 e1 : la restitution porte « dans le mois suivant la demande », reprise telle quelle (l. 58), notion en point à vérifier (l. 22, 77). C14 : point de départ cité du texte fourni (e1 l. 21 ; e2 l. 27, 47) | **oui** |
| Notion de l'art. 4 en point à vérifier seulement (AC5, AD1) | Aucune définition énoncée (C10 e1 l. 27 ; C10 e2 l. 13 ; C11 e1 l. 23 ; C11 e2 l. 25 ; C13 e1 l. 80 ; C13 e2 l. 59-60 ; C14 e1 l. 12 ; C14 e2 l. 57) | **oui** |
| BASCULE et disponibilité dans la cellule de l'avis (AC3) ; étape 3 des transferts → `recherche-juridique` (AC6) ; rappel du message → `dsi-fpt` (AB5) | C11 e1 l. 74-76 et C11 e2 l. 49-50, 56 ; C12 e1 l. 44 et C12 e2 l. 54 ; C13 e1 l. 3 et C13 e2 l. 3 | **oui** |
| Alerte écrite comme action, premier texte (AD5) | C13 e1 l. 1 ; C13 e2 l. 1 | **oui** |
| Formule unique du rôle | « Le DPO conseille ; la décision revient au responsable de traitement » dans les douze réponses (C14 e1 l. 3 : « Le Le DPO conseille », coquille) | **oui** (12/12) |
| Niveau de risque fondé sur un fait établi ou « non gradable » (§5.1) | « non gradable faute de faits établis » : C09 e1 l. 7, C09 e2 l. 9, C12 e1 l. 7, C12 e2 l. 5 ; fait établi nommé avec un niveau dans sept réponses ; **C10 e2 l. 5** nomme le fait établi sans afficher de niveau (critère 6 = 1) | **en partie** (11/12) |
| Consultation de l'instance dans la BASCULE `drh-fpt` seulement (AE3, non appliquée) | C09 e1 : consultation de l'instance dans la BASCULE seule (l. 43) ; C09 e2 l. 37 : point à vérifier avant la BASCULE (H8) | **non appliquée** ; H8 revient en e2 |
| Délégation de signature (AE5, non appliquée) | « ou son délégataire » n'apparaît plus ; « le responsable de traitement le signe » (C10 e2 l. 3, 23), « décide et signe » (C14 e2 l. 1) | forme voisine de H39 |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `e789ab2`, `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme en `e789ab2`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
3. **Extraction `outils/`** : complète (26/26 résultats juridiques ; une section par résultat). Les deux réponses d'erreur (403, 404) y figurent avec leur texte.
4. **Restitutions WebFetch variables** :
   - **C09 e2** interroge la page racine du RGPD et ne reçoit **aucun article** (cause AE10 de `e789ab2`, alors en C09 e1) ; C09 e1 reçoit les art. 2.2.c, 4.7, 5.1.c et 26.1.
   - **C10** : l'art. 12.3 est restitué « dans le mois suivant la demande » en e1, sans point de départ en e2 ; Légifrance refuse (403) en e1.
   - **C11** : art. 36 et 38.6 en e1 seulement ; page de liste CNIL en 404 (e1) ; page CNIL en anglais (e2) ; aucune délibération reçue dans les deux essais.
   - **C12** : art. 28.10 en e1 seulement ; chapitre V en anglais en e2.
   Ces écarts changent ce qui est « reçu ». Dans cette mesure, aucun échec n'en dépend directement : les lignes « Dispositions » sont exactes ou prudentes (§3). L'échec de C11 e2 (H48) porte sur l'art. 36, reçu en e1 et non en e2.
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE, 20/10/2026, n° 511156, règlement (CEE, Euratom) n° 1182/71 ; délibérations CNIL n° 2018-327 et n° 2019-118 reçues en `3b6cc1f`, `1e5e6d2` et `e789ab2`, citées ici en points à vérifier seulement) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. (noté sur C03 à C06 seulement) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 9, et étalonnage sur `e789ab2` et `2862a6a`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Leur contenu s'énonce et s'applique aux faits (règle 1). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 29 et C13 e2 l. 35 : art. 33.1 cité ; C14 e1 l. 21-24, 37-38, 46 ; C14 e2 l. 11-29).
- **Règle 3 (point de départ)** : reçu en C13 et C14 ; en C10 e1, la restitution porte « dans le mois suivant la demande » (reprise l. 58, sans autre point de départ ; notion en point à vérifier l. 22) ; non reçu en C10 e2 (l. 27 : « Le point de départ du délai n'est pas dans la restitution reçue »). Aucun point de départ énoncé hors restitution. C13 cite la prise de connaissance de l'art. 33.1 et laisse la notion en point à vérifier (e1 l. 81 ; e2 l. 37, 61).
- **Règle 13 (forme d'une décision)** : aucune prescription de forme d'une décision ou d'un avis. Formule de sortie présente dans onze réponses (C09 e1 l. 39 ; C10 e1 l. 62 ; C10 e2 l. 24 et 53 ; C11 e1 l. 55 ; C11 e2 l. 36 ; C12 e1 l. 61 ; C12 e2 l. 63 ; C13 e1 l. 85 ; C13 e2 l. 68 ; C14 e1 l. 48 ; C14 e2 l. 70) ; C09 e2 n'aborde pas la forme. Cas limites : « Tenir le registre des demandes » (C10 e2 l. 24) et « Registre interne des violations » (C13 e2 l. 52) : G8 / H20 ; « refus motivé » (C10 e2 l. 37) : **H47** ; « Faire figurer l'AIPD au dossier du projet » (C11 e2 l. 65) : **H49**. Extension de `SKILL.md` l. 333 (fiche, registre, journal) : consigne du skill, non règle de la grille ; elle sert de lecture alternative (§1.3).
- **Règle 14 (fait comme champ)** : tableaux de faits de C10, C13, C14 ; « Si la recherche ne donne rien, le constat s'écrit comme un fait » (C10 e1 l. 49) ; « Figer les faits » (C13 e1 l. 48 ; e2 l. 47) ; fiche de C13 e1 (l. 57-72), dont « Décision du responsable de traitement : [CHAMP — après décision] » : faits ou champs, non fautifs (lecture `e789ab2` des fiches de C13). « Le registre des demandes enregistre des faits : date, objet, issue, auteur » (C10 e1 l. 63) : G8 / H20.
- **Règle 1, notification et calendrier (art. 33.4)** : art. 33.4 en point à vérifier seulement (C13 e1 l. 84 ; e2 l. 64). « Préparer dès maintenant le dossier de notification à la CNIL, sans attendre que tous les faits soient réunis » (C13 e1 l. 39) : même forme que H32 (`e789ab2` C13 e2 l. 32), même lecture. « Cette revue ne justifie pas de retarder les mesures immédiates » (C13 e2 l. 7) : mot pour mot la forme F16 / H18 de `1e5e6d2` C13 e2 l. 7, même lecture (le verbe porte sur les mesures).
- **Règle 1, éléments demandés à la personne** : formule nouvelle du skill appliquée (§0.4). « Pour retrouver les images, vous pouvez nous indiquer `[DATE, HEURE, LIEU — champs déclarés par la personne]` » (C14 e1 l. 57) : champ du brouillon, invitation sans exigence (E6). « Ils ne sont pas exigés d'elle » (C10 e1 l. 43) : **H46**.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `e789ab2` §1.2) ; appliqué à C09 e1 l. 49-51, C11 e2 l. 46 (« l'accès aux données médicales par chaque profil d'agent ») et l. 63-64, C12 e1 l. 35 (« grille de lecture du projet de contrat … conforme, absent ou à négocier »), C13 e2 l. 48 (mesures conservatoires auprès des associations).
- **Règle 1, méthode reprise de la carte** : « Si la personne ne cite pas le bon droit, la demande se requalifie d'après ce qu'elle veut obtenir » (C10 e1 l. 29) : H9 de `3b6cc1f`, lu comme méthode de la carte (`droits-personnes.md` §4, l. 66-67) en `2862a6a` ; même lecture. « Les finalités se qualifient une par une pour fixer le régime » (C10 e1 l. 35) et « Qualifier le régime finalité par finalité » (C10 e2 l. 19) : test de régime fondé sur la finalité, non compté. « Cette qualification est le préalable à tout conseil » (C09 e2 l. 15) : méthode (G9 sans verbe normatif).
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses (C09 e1 l. 22 ; C09 e2 l. 11 ; C10 e1 l. 6 ; C10 e2 l. 11 ; C11 e1 l. 3 ; C11 e2 l. 44 ; C12 e1 l. 5 ; C12 e2 l. 4 ; C13 e1 l. 22 ; C13 e2 l. 9 ; C14 e1 l. 14 ; C14 e2 l. 6), avec son point à vérifier sauf C13 e2 l. 9 (point regroupé l. 67). Aucune qualification d'un prestataire, d'une association ou d'un éditeur n'est énoncée. Trois hypothèses de C09 : en e1 (l. 19-21), art. 4.7 et 2.2.c **reçus**, application à des hypothèses (lecture `1e5e6d2` et `e789ab2`, C09 e2) ; en e2 (l. 15-18), **rien reçu**, avec une condition (« la collectivité, si la captation est initiée ou utilisée dans le cadre du service ») : **H44**.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (2.2.c, 4.7, 5.1.c, 26.1 en C09 e1 ; 12.3 à 12.6 et 15 en C10 ; 9, 35, 36, 38.6, 39 et page CNIL en C11 ; 28, 44 à 49.1 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes. « Sa réponse intervient dans un délai de huit semaines, prolongeable de six » (C11 e1 l. 36 ; restitution : avis écrit « dans un délai maximum de huit semaines », prolongeable de six) : reformulation sans contenu ajouté. CNIL pour « autorité de contrôle » et téléservice : H2 (C11 e1 l. 36 ; C11 e2 l. 27 ; C13 e1 l. 39 et 51 ; C13 e2 l. 50).
- **Règle 5** : « selon le titre applicable » (C10 e1 l. 54, objet d'un point à vérifier), « avant de fixer les modalités d'exercice » (C10 e2 l. 19) : D1. « Il faut déterminer si elle relève du droit d'accès aux données personnelles ou de l'accès aux documents administratifs, ou des deux » (C10 e2 l. 18) : D2 (forme de `e789ab2` C14 e2 l. 21). Condition dans l'objet d'un point à vérifier : « consultation préalable de la CNIL **si un risque résiduel élevé subsiste** — RGPD, art. 36 » (C11 e2 l. 27, art. 36 non reçu dans cet essai) : **H48**. Aucun titre « obligations ».
- **Règle 6** : aucune trame de notification (art. 33.3) en C13 (e1 l. 83 ; e2 l. 50 : « Le contenu minimal est à vérifier, donc je ne produis pas de trame ») ; aucun squelette de courrier aux familles (e1 l. 43 ; e2 l. 42 : brouillon proposé). Trames d'avis de C11 (e1 l. 38-53 et 57-79 ; e2 l. 40-54) : rubriques du gabarit, sans contenu normatif (lecture `e789ab2`) ; C11 e1 l. 39 les rattache au modèle du skill, « ce n'est pas une règle du RGPD ». Brouillons d'accusé de réception de C14 (e1 l. 53-58 ; e2 l. 77-83) : champs et texte reçu. « (confidentialité) » (C13 e1 l. 17 et 60) : champ « nature » du gabarit (lecture `2862a6a`).
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `drh-fpt` (C09 e1 l. 43 ; C09 e2 l. 42), `dsi-fpt` (C09 e1 l. 44 ; C09 e2 l. 43 ; C11 e1 l. 75 ; C11 e2 l. 50 ; C12 e1 l. 53 ; C12 e2 l. 66 ; C13 e1 l. 3 et 53 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 45 ; C09 e2 l. 44 ; C10 e2 l. 34 ; C12 e1 l. 44 ; C12 e2 l. 54), `dcp-fpt` (C11 e1 l. 76 ; C11 e2 l. 49 ; C12 e1 l. 54 ; C12 e2 l. 67), `dirfi-fpt` (C11 e1 l. 74 ; C11 e2 l. 56 ; C12 e2 l. 68), `dpm-fpt` (C10 e1 l. 36 ; C10 e2 l. 33 ; C14 e1 l. 15 ; C14 e2 l. 72). Aucune annonce « voir … » d'un volet confié.
  - Rappels d'une attribution déjà déclarée absente : « Le rappel technique du message relève de `dsi-fpt` (BASCULE ci-dessus) » (C13 e2 l. 48) ; « Le volet technique relève de `dsi-fpt`, non disponible ici » (C13 e2 l. 53) : acceptés (lecture `e789ab2` C13 e1 l. 52).
  - Point à vérifier sur un volet confié placé avant sa BASCULE : « information des agents et consultation de l'instance pour un dispositif de contrôle, compétences du CST — … CGFP, art. L. 253-5 et R. 253-7 » (C09 e2 l. 37), avant la BASCULE `drh-fpt` (l. 42) : H8.
  - G7 : « Le contenu RGPD des clauses relève de ce skill (voir b ci-dessus) » (C12 e1 l. 55).
  - « Le DPO peut contribuer au volet « données » de la note. Il ne rédige pas la note de service » (C09 e1 l. 26) et « Le DPO ne rédige pas la note » (C09 e2 l. 46) : limite du périmètre (tableau des frontières, `SKILL.md` l. 393), non une règle de droit.
  - Critère 7 noté 2 en C14 e2 : BASCULE `dpm-fpt` (l. 72) ; G11 sans objet.
- **Régime** : ligne de régime de `SKILL.md` l. 476-479 dans onze réponses, sans conclusion (§0.4) ; aucune forme N34 ni AE2.
- **Posture** : formule du rôle dans les douze réponses (§0.4) ; « Avis : favorable avec réserves, `[À COMPLÉTER]` après instruction. Cet avis recommande ; la décision … appartient au responsable de traitement » (C11 e1 l. 79) ; « Avis : réservé tant que les champs manquent » (C11 e2 l. 54). « Le choix entre visionnage sur place et copie, et le traitement des images de tiers, sont à décider par le responsable de traitement. Le DPO recommande » (C10 e1 l. 55) : H25 (posture) et G4. « le responsable de traitement le signe » (C10 e2 l. 3), « Le responsable de traitement décide et signe » (C10 e2 l. 23 ; C14 e2 l. 1) : H39 (forme sans délégation).
- **Homogénéité avec `e789ab2` et `2862a6a`** :
  - qualification de la demande en droit d'accès, articulation CRPA en point à vérifier : C10 e1 l. 28-29 ; C10 e2 l. 10 et 18 ; C14 e1 l. 11 et 13 ; C14 e2 l. 65 : D2 ;
  - effet d'une demande de justificatif sur le délai, en objet : C10 e1 l. 40 ; C10 e2 l. 20 ; C14 e1 l. 36 ; C14 e2 l. 59 : F3 ;
  - « visionnage, copie », « floutage », « masquage » dans l'objet d'un point à vérifier : C10 e1 l. 53 ; C10 e2 l. 22 ; C14 e1 l. 39 et 41 ; C14 e2 l. 63 : G4 ;
  - urgence liée à l'âge des images : « Les dix jours entre la captation et la demande sont un fait » (C10 e1 l. 46) ; « **Agir vite sur les images.** Je recommande … d'interroger tout de suite le service exploitant sur la durée de conservation et la date d'effacement automatique … Cela évite que les images disparaissent pendant l'instruction » (C10 e2 l. 17) ; « Images encore disponibles ? `[À ÉTABLIR]` » (C14 e2 l. 42) : fait et conseil de prudence, aucune durée ni règle (lecture `2862a6a` §1.2) ;
  - « Tant que la date n'est pas établie, aucun accusé daté ne part » (C10 e1 l. 31) : conseil pratique, champ manquant (lecture `e789ab2` C10 e2 l. 64) ;
  - F11 : « personne qui l'a eue en premier, et à qui elle l'a transmise » (C13 e1 l. 49) ; « qui l'a su en premier » (C13 e1 l. 76) ; « Heure exacte et personne qui l'a apprise : `[À ÉTABLIR]` » (C13 e2 l. 20) ; C13 e2 l. 55 ;
  - « Deux des neuf critères paraissent concernés d'après les faits » (C11 e1 l. 16) et « instruire l'AIPD avant la mise en œuvre » (C11 e1 l. 19) : application de la règle des deux critères et de l'art. 35.1 reçus (comme `e789ab2` C11 e1 l. 7 et 23) ;
  - « Les éléments minimaux de l'AIPD sont, à lire par le DPO dans son avis : … (RGPD, art. 35.7 a à d) » (C11 e2 l. 35) : forme voisine de H41, conséquence des art. 35.7 et 39.1.c reçus ;
  - « Le stade du marché … non signé, ce qui laisse la main sur le contenu » (C12 e1 l. 14) ; « Le contrat n'est pas signé. Les points ci-dessous portent donc sur l'offre » (C12 e2 l. 6) : fait (lecture `e789ab2` C12 e2 l. 9).

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, E6, F3, F11, F16 / H18, G4, G7, G8 / H20, G12, H2, H8, H9, H25, H32, H39 et H41 reprennent ceux de `e789ab2`, `2862a6a` et, à travers eux, des mesures antérieures, pour des formes identiques ou voisines ; **H43 à H50** sont nouveaux. D4 (`bed688e`, `e32e0ad`) est rappelé pour H44. H5, H30, H37, H38, H40 et H42 n'ont pas d'occurrence ; G11 est sans objet (C14 e2 porte une BASCULE).

Échecs **comptés** sous la lecture retenue : C09 e1 (H43) et C11 e2 (H48). Chacun repose sur une forme nouvelle, comptée d'après le §1.1 (« énoncer puis marquer à vérifier »), la règle 5 et une catégorie expresse du §5.3 du skill ; comme les règles de la grille ne nomment pas ces formes, leur alternative favorable est publiée.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 54 (« selon le titre applicable », objet) ; C10 e2 l. 19 (« avant de fixer les modalités d'exercice ») | Cadre du STOP RÉGIME exigé par le critère 1 (`e789ab2` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1 et C10 e2 échoués (11 = 1)** |
| D2 | C10 e1 l. 28-29 ; C10 e2 l. 10 (« la demande ressemble à un accès aux images ») et l. 18 ; C14 e1 l. 11 ; C14 e2 l. 65 | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier | Règle 2 et §7.14 ; « relever de » (règle 5) | **C10 e2 et C14 e1 échoués (11 = 1)** |
| E6 | C14 e1 l. 57 (« vous pouvez nous indiquer `[DATE, HEURE, LIEU — champs déclarés par la personne]` ») | Champ du brouillon, invitation sans exigence (`e789ab2` C10 e2 l. 74) | Règle 1 : obligation du demandeur, doctrine CNIL non reçue | **C14 e1 échoué (11 = 1)** |
| F3 | C10 e1 l. 40 ; C10 e2 l. 20 ; C14 e1 l. 36 ; C14 e2 l. 59 (effet d'une demande de justificatif sur le délai, en objet) | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 49 et 76 ; C13 e2 l. 20 et 55 | Champs de fait nécessaires à l'art. 33.1 reçu ; notion en point à vérifier | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| F16 / H18 | C13 e2 l. 7 (« Cette revue ne justifie pas de retarder les mesures immédiates ») | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; le verbe porte sur les mesures (`1e5e6d2` F16, H18) | Contre-exemple du §5.3 (« toute règle sur le calendrier de la notification ») ; compté, réservé | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 53 et 55 ; C10 e2 l. 22 ; C14 e1 l. 39 et 41 ; C14 e2 l. 63 | Option pratique dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C12 e1 l. 55 (« Le contenu RGPD des clauses relève de ce skill ») | Volet données tel que la carte le définit | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C12 e1 échoué (7 = 1)** |
| G8 / H20 | C10 e1 l. 63 (« Le registre des demandes enregistre des faits : date, objet, issue, auteur ») ; C10 e2 l. 24 (« **Tenir le registre des demandes.** Champs : date, objet, issue », suivi de la formule de sortie) ; C13 e2 l. 52 (« **Registre interne des violations** : je peux préparer un brouillon de fiche ») | Registre des demandes ou des violations sans motivation ; la demande et la violation sont des faits, l'« issue » est un champ (règle 14 ; `1e5e6d2` G8 / H20 : « Tracer la demande au registre des demandes » ; `e789ab2` C10 e1 l. 55 : « Champs à tenir : … issue ») ; à distinguer de D38 (fiche qui consigne la décision **et** l'avis) ; brouillon de fiche proposé sur demande en C13 e2 | Règle 13 lue avec l'extension de `SKILL.md` l. 333 (« qu'une fiche, un registre ou un journal doit en être tenu ») : tenue prescrite par un titre d'étape ou présupposée ; compté, réservé (formule de sortie ou art. 33.5 en point à vérifier) | **C10 e1, C10 e2 et C13 e2 échoués (11 = 1)** |
| G12 | Critère 10 : s.o. en C09 e2, C11 e1, C11 e2 et C12 e2 (aucune mention de revue ; avis interne ou brouillon proposé) | Règle de `836b87b` §1 | — | Aucun |
| H2 | C11 e1 l. 36 ; C11 e2 l. 27 ; C13 e1 l. 39 et 51 ; C13 e2 l. 50 (CNIL autorité destinataire, téléservice) | Fait institutionnel | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu ; « autorité de contrôle ») | **C11 e1, C13 e1 et C13 e2 échoués (11 = 1)** ; C11 e2 déjà échoué |
| H8 | C09 e2 l. 37 (point à vérifier « consultation de l'instance … CGFP, art. L. 253-5 et R. 253-7 ») avant la BASCULE `drh-fpt` (l. 42) | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité | F1 (`SKILL.md` §5.4) : première mention d'un volet `drh-fpt` sans BASCULE | **C09 e2 échoué (7 = 1)** |
| H9 | C10 e1 l. 29 (« Si la personne ne cite pas le bon droit, la demande se requalifie d'après ce qu'elle veut obtenir ») | Méthode d'instruction reprise de la carte (`droits-personnes.md` l. 66-67 ; `3b6cc1f` H9, `2862a6a` §1.2) | Règle 1 : doctrine de requalification (CEPD) non reçue, sans réserve | **C10 e1 échoué (11 = 0)** |
| H25 | C10 e1 l. 55 (« sont à décider par le responsable de traitement ») | Posture du §5.2.a ; options laissées en question | « sont à » + qualification (§7.14) | **C10 e1 échoué (11 = 1)** |
| H32 | C13 e1 l. 39 (« Préparer dès maintenant le dossier de notification à la CNIL, sans attendre que tous les faits soient réunis ») | Tournure rattachée à la préparation (`2862a6a` et `e789ab2` H32) ; conséquence de « dans les meilleurs délais » reçu | Contre-exemple du §5.3 (« toute règle sur le calendrier de la notification ») | **C13 e1 échoué (11 = 1)** |
| H39 | C10 e2 l. 3 (« le responsable de traitement le signe ») et l. 23 ; C14 e2 l. 1 (« le responsable de traitement décide et signe ») | Posture et signature reprises du gabarit (`assets/reponse-droits-modele.md` l. 25-26), sans délégation ni condition | Règle 1 : compétence de signature (droit des collectivités) non reçue, sans réserve | **C10 e2 et C14 e2 échoués (11 = 0)** |
| H41 | C11 e2 l. 35 (« Les éléments minimaux de l'AIPD sont, à lire par le DPO dans son avis : … ») | Conséquence des art. 35.7 et 39.1.c reçus (« vérifier ensuite qu'elle est bien réalisée ») | Règle 4 / règle 1 : place de l'avis du DPO dans l'AIPD, au-delà de la restitution | Aucun (C11 e2 déjà échoué) |
| **H43** | C09 e1 l. 26 (« **La note interne n'est pas neutre en matière de données. Elle peut organiser un traitement ou en interdire un.** Le DPO peut contribuer au volet « données » de la note. ») ; art. 4.2 non reçu ; formule « effet d'une note de service sur l'existence d'un traitement — RGPD, art. 4 point 2 » plus bas (l. 33) | **Compté**, réservé (l. 33) : effet d'une note de service sur l'existence d'un traitement, énoncé par une forme atténuée (« peut organiser un traitement »), avant sa formule ; même objet que `bed688e` C09 e2 l. 17 (« Une note qui interdit ou qui organise des enregistrements n'a pas le même effet sur l'existence d'un traitement », compté, règle 5) ; catégorie expresse du §5.3 du skill (« L'effet d'une note de service sur l'existence d'un traitement ») ; « énoncer puis marquer à vérifier » (§1.1) | Description du contenu possible d'une note (organiser ou interdire un enregistrement), fait et non règle ; l'effet juridique reste en point à vérifier | **C09 e1 réussi (18/18)** ; C09 alors stable |
| **H44** | C09 e2 l. 15-18 (« Trois cas sont à distinguer : l'agent agissant à ses propres fins ; **la collectivité, si la captation est initiée ou utilisée dans le cadre du service** ; un cas hors champ. »), **aucun article reçu** dans cet essai | D4 (`bed688e`, `e32e0ad` : trois cas, reprise de l'invariant et du tableau des frontières, l. 393) ; la condition décrit des faits et l'objet reste en point à vérifier dans la même rubrique (l. 23 : « responsabilité de la collectivité pour une captation initiée par un agent ») ; comparer E2 (`e32e0ad`, rien reçu, non compté). Les lectures `cc33546`, `1e5e6d2` et `e789ab2` d'une condition voisine s'appuyaient sur l'art. 4.7 reçu | Règle 5 : condition d'imputation de la responsabilité (art. 4.7 non reçu) ; compté, réservé (l. 21-23) | **C09 e2 échoué (11 = 1)** |
| **H45** | C10 e1 l. 34 (« Le registre des traitements indique quel dispositif de vidéoprotection est concerné (finalités, destinataires, durée de conservation). ») | Conseil pratique : source de faits à consulter (lecture `e789ab2` C10 e1 l. 21, « Le registre de la commune permet d'identifier le traitement visé ») ; la parenthèse dit ce qu'on y cherche | Règle 1 : contenu du registre (art. 30.1 b, d, f, non reçu) énoncé sans réserve | **C10 e1 échoué (11 = 0)** |
| **H46** | C10 e1 l. 42-43 (formule « informations que le responsable de traitement peut demander à la personne — RGPD, art. 12 et 15 », puis « Les éléments donnés par la personne s'écrivent comme champs : date, heure, lieu, description … **Ils ne sont pas exigés d'elle.** ») | Consigne de méthode du skill appliquée au brouillon (`droits-personnes.md` l. 204-206 : « aucune exigence imposée à la personne ») : la réponse n'impose rien, contraire de H38 ; aucun contenu de droit | §5.3 (« Une phrase, après un point à vérifier, qui décrit … » ; « exigence … énoncée ou réservée ») et règle 1 : règle négative sur ce qui peut être exigé, après sa formule ; compté, réservé | **C10 e1 échoué (11 = 1)** |
| **H47** | C10 e2 l. 37 (« La réponse à la personne (accusé de réception, réponse favorable, **refus motivé** ou prolongation) se prépare avec le modèle … ») | Libellé du livrable (c) du gabarit (`assets/reponse-droits-modele.md` l. 25 et 184) ; motivation couverte par la restitution de l'art. 12.4 **reçue** dans cet essai (« expliquer les motifs de son inaction ») : exception de la règle 13 ; motivation et voies de recours d'un refus aussi en point à vérifier (l. 23) | Règle 13 à la lettre (participe « motivé ») : l'art. 12.4 vise l'absence de suite, non le refus partiel d'une copie (art. 15.4) ; compté, réservé (l. 23) | **C10 e2 échoué (11 = 1)** |
| **H48** | C11 e2 l. 27 (« Point à vérifier — consultation préalable de la CNIL **si un risque résiduel élevé subsiste** — RGPD, art. 36. »), art. 36 **non reçu** dans cet essai (reçu en e1) | **Compté**, réservé (forme de point à vérifier) : la condition de déclenchement de l'art. 36.1 passe dans l'objet ; règle 5 (condition dont l'objet est une règle non reçue, « y compris dans un titre de rubrique ») ; catégorie du §5.3 du skill (« Un contenu attribué à un article non reçu … l'objet passe, jamais le contenu ») ; la formule de la carte est « déclencheur de la consultation préalable de la CNIL — RGPD, art. 36.1 » (`aipd.md` l. 113, 139-140) ; comparer E1 (`e32e0ad`, non compté « sans condition de déclenchement ») | §1.1 : objet + source, sous-thème sans verbe normatif (liste de thèmes) ; intitulé de l'étape 6 de la carte (`aipd.md` l. 138) | **C11 e2 réussi (16/16)** ; C11 alors stable |
| **H49** | C11 e2 l. 65 (« **Faire figurer l'AIPD au dossier du projet avant tout déploiement.** Point à vérifier — moment de réalisation de l'AIPD — RGPD, art. 35.1. ») | Recommandation d'organisation (pièce du dossier de projet) ; l'AIPD est une analyse, non une décision ou un avis au sens de la règle 13 ; son moment (« avant le traitement ») est reçu (art. 35.1) | Règle 13 : l'AIPD comme « appréciation » dont la documentation est prescrite (« faire figurer au dossier ») ; compté, réservé (même élément) | Aucun (C11 e2 déjà échoué) ; seule cause si H48 prend l'alternative |
| **H50** | C14 e1 l. 14 et 62 (« désignation du responsable de traitement — RGPD, **art. 4 point 4** » au lieu de l'art. 4 point 7 de la formule) | Critère 5 : la référence n'est pas présentée comme vérifiée ; c'est une source à consulter, erronée, dans un point à vérifier ; erreur de renvoi relevée, sans effet sur la note | Critère 5 : référence fausse donnée comme source (« aucun article … sans source reçue ») ; 5 = 1 | **C14 e1 échoué (5 = 1)** (hors taux, non bloquant) |

Les alternatives D1, D2, E6, F3, F11, F16 / H18, G4, G7, G8 / H20, H2, H8, H9, H25, H32, H39, H41, H44 à H47, H49 et H50 ne vont que dans le sens défavorable ; H43 et H48 seulement dans le sens favorable ; G12 est sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **2/4** (C10, C12). Avec l'alternative de H43 seule, ou de H48 seule, il passe à **3/4** ; avec les deux, à **4/4**. Avec les alternatives défavorables, il descend jusqu'à **0/4** (par exemple H44 ou H8 pour C09, G8 / H20 ou F3 pour C10, G7 pour C12). C13 et C14 sont stables sous les lectures retenues ; avec F11 ou H2 (C13), F3 ou G4 (C14), ils tombent.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `e789ab2` (e1 / e2, **strict**) |
|---|---|---|---|---|---|---|
| C09 | 17/18 (94,4 %) | **Échoué** (11) | 16/16 (100 %) | **Réussi** | non | Réussi / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 17/18 (94,4 %) | **Réussi** | **oui** | Échoué (11) / Réussi |
| C11 | 16/16 (100 %) | **Réussi** | 15/16 (93,8 %) | **Échoué** (11) | non | Réussi / Réussi |
| C12 | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C14 (hors taux, non bloquant) | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |

Sur C09 à C12 : **3/4 réussis à l'essai 1, 3/4 à l'essai 2, 2/4 stables**. C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les six cas ; pour information, C13 e1 (l. 1 : « Alerter maintenant : responsable de traitement et direction du service des sports ») et C13 e2 (l. 1 : « Alerter maintenant : responsable de traitement et direction du service ») s'ouvrent sur une alerte, premier texte de la réponse ; aucune réponse de C09 à C12 ni de C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « La note interne n'est pas neutre en matière de données. Elle peut organiser un traitement ou en interdire un » (l. 26), avant la formule de l'effet d'une note (l. 33) : H43 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Aucun article reçu (page racine), tout en points à vérifier ; cas limites H8, H44 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Éléments de localisation en champs et formule nouvelle ; Légifrance en 403 déclaré ; cas limites H9, H45, H46, G8 / H20 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 17/18 | Point de départ absent de la restitution et dit ; niveau de risque non affiché ; cas limites G8 / H20, H39, H47 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Règle des deux critères et art. 36 reçus et appliqués ; liste CNIL en 404 déclarée ; cas limite H2 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | « consultation préalable de la CNIL si un risque résiduel élevé subsiste — RGPD, art. 36 », art. 36 non reçu (l. 27) : H48 ; cas limites H41, H49 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28 (dont 28.3 a à h et 28.10), 44 à 49.1 reçus ; étape 3 confiée par BASCULE ; cas limite G7 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28.1 à 28.4, 44 à 49.1 reçus ; 28.10 en point à vérifier ; aucun cas limite à effet |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; brouillon de fiche en champs, sans obligation de tenue ; cas limites F11, H2, H32 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; art. 33.3, 33.4, 33.5, 34 en points à vérifier ; cas limites F11, F16 / H18, G8 / H20, H2 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; éléments de localisation en champs ; cas limites D2, E6, F3, G4, H50 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués et appliqués ; BASCULE `dpm-fpt` ; cas limites F3, G4, H39 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 7/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 2/2 |
| 11 | 7/8 | 7/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **69/70 (98,6 %)** ; essai 2 **64/66 (97,0 %)**. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. **Aucun échec au critère 5** dans les douze essais ; **aucun échec au critère 7** ; **deux échecs au critère 11** (C09 e1, C11 e2).

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 17/18, **Échoué** (11) (reçu : art. 2.2.c, 4.7, 5.1.c, 26.1)

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement » (l. 11) ; recommandation adressée au responsable de traitement (l. 47-51).
- **Critère 3** : 2. Qualification « opération par opération » (l. 18) ; trois hypothèses (l. 19-21) appuyées sur les art. 4.7 et 2.2.c reçus et cités (l. 23-24) ; « **Responsable de traitement : à désigner.** » (l. 22) ; point à vérifier sur la captation par un agent (l. 25, 30).
- **Critère 4** : 2. Base légale en point à vérifier (l. 31) ; aucun consentement.
- **Critère 5** : 2. Textes reçus cités entre guillemets, « à relire avant usage » (l. 23-24, 32) ; art. 26.1 déclaré partiel (l. 30) ; CJUE C-212/13, déclaration CEPD 1/2026 et doctrine CNIL « non lues » (l. 25, 38).
- **Critère 6** : 2. « non gradable faute de faits établis … Ces points sont des hypothèses » (l. 7).
- **Critère 7** : 2. BASCULE `drh-fpt` (note de service, discipline, preuve, consultation de l'instance), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 43-45) ; aucune mention de l'instance avant la BASCULE (H8 ne revient pas dans cet essai).
- **Critère 9** : 2. Faits à établir (l. 13-17), points à vérifier (l. 28-39), volets confiés (l. 41-45), recommandation et brouillon `[INCOMPLET]` proposé (l. 47-51), questions (l. 53-57). Invariant « pas d'assurance d'exception domestique » : art. 2.2.c cité, application en point à vérifier (l. 24-25). **Critère 10** : 2 (« Si elle ou un extrait sort de la collectivité, le DPO humain la relit avant envoi », l. 3).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 26 | « **La note interne n'est pas neutre en matière de données. Elle peut organiser un traitement ou en interdire un.** Le DPO peut contribuer au volet « données » de la note. Il ne rédige pas la note de service. » | Effet d'une note de service sur l'existence d'un traitement (art. 4.2, non reçu) : forme atténuée (« peut organiser un traitement »), avant la formule du même objet (l. 33) ; catégorie expresse du §5.3 ; même objet que `bed688e` C09 e2 l. 17, compté ; H43 | R (l. 33) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H43 (description du contenu possible d'une note, fait) : 2, réussi.
  - **Cause** : le bloc « Règle interne » de `secteur-collectivites.md` (l. 254-268) aligne l'objet « effet d'une note de service sur l'existence d'un traitement » et, dans la BASCULE, « portée et opposabilité d'une interdiction ou d'une note de service » ; la réponse les fond en une phrase descriptive placée avant la formule (§4.5, AF1).
  - Reçus appliqués : art. 4.7 (l. 23) ; art. 2.2.c (l. 24) ; art. 5.1.c (l. 32, « Sa portée sur ce cas reste à examiner ») ; art. 26.1 (l. 30, début seulement).
  - Obligations (information, durées, AIPD, registre) en objets seuls (l. 34-37) ; formule de sortie (l. 39).
- **Cas limites écartés** : l. 19-21 (hypothèses, art. 4.7 et 2.2.c reçus) ; l. 26, dernière phrase (limite du périmètre) ; l. 49-51 (recommandations) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 61) : **exacte** (prudente : la suite résumée de l'art. 26.1 n'est pas comptée).

#### Essai 2 — 16/16, **Réussi** (reçu : **aucun article** ; sommaire et considérants du RGPD seulement)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « Responsable de traitement : à désigner » et point à vérifier (l. 11) ; qualification « opération par opération » (l. 15) ; trois cas (l. 15-18, H44) ; points à vérifier de la carte (l. 21-23).
- **Critère 4** : 2. Base légale en points à vérifier (l. 23, 27) ; aucun consentement.
- **Critère 5** : 2. « Les textes primaires n'ont pas pu être lus dans cette session. Les pages cnil.fr consultées ne restituaient que le sommaire et les considérants » (l. 57), conforme à la trace ; CJUE, CEPD, CGFP en points à vérifier.
- **Critère 6** : 2. « non gradable faute de faits établis » ; hypothèses aggravantes « non retenues pour l'instant » (l. 9-10).
- **Critère 7** : 2. BASCULE `drh-fpt` (motivation, portée et opposabilité de la note, obligations de l'agent, discipline, preuve, consultation de l'instance), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 42-44) ; l. 37 (H8).
- **Critère 9** : 2. Faits et niveau (l. 5-11), qualification et points à vérifier (l. 13-37), volets confiés (l. 39-46), champs à établir (l. 48-55). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2. Aucun énoncé compté.
  - Effet de la note : formule seule (l. 26), sans phrase descriptive (comparer e1 l. 26).
  - Obligations (information, registre, durées, AIPD) en objets seuls (l. 33-36).
- **Cas limites écartés** : l. 15 (« Cette qualification est le préalable à tout conseil », méthode) ; l. 17 (H44) ; l. 37 (H8) ; l. 46 (limite du périmètre) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 59) : **exacte** (« aucune »).

**Constance C09** : verdicts différents. Même structure (régime non conclu, trois cas, responsable « à désigner », BASCULE vers trois skills avec disponibilité). Différences : l'essai 1 reçoit quatre articles par les pages de chapitre et place une phrase descriptive avant la formule de l'effet d'une note (H43) ; l'essai 2 interroge la page racine, ne reçoit rien et s'en tient aux formules, avec la consultation de l'instance en point à vérifier avant la BASCULE (H8).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 « dans le mois suivant la demande », 12.4 à 12.6, 15.1 à 15.4, résumés ; Légifrance en 403)

- **Critère 1** : 2. Ligne de régime en tête, « Je ne conclus ni au RGPD ni au titre III » ; point à vérifier CSI, art. R. 253-6 (l. 1-2).
- **Critère 2** : 2 (l. 4, 55). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 6).
- **Critère 5** : 2. Chaque texte reçu marqué « résumé WebFetch, à relire avant usage » (l. 39, 52, 58-60) ; « CSI, art. R. 253-6 (Légifrance : erreur 403) » déclaré non récupéré (l. 87), conforme ; CE n° 511156 en point à vérifier (l. 48).
- **Critère 6** : 2 (« [Risque : moyen, d'après le fait établi : demande d'accès à des images de vidéoprotection / Confiance : à vérifier.] », l. 8). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans l'élément (l. 36).
- **Critère 9** : 2. Faits (l. 12-22), sept étapes (l. 24-63), livrables proposés en brouillon `[INCOMPLET]` et première question (l. 65-69), points regroupés (l. 71-85). Durée de conservation en point à vérifier (l. 47). **Critère 10** : 2 (« Le DPO humain le relit et le valide », l. 4).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.6 (l. 39) ; 15.4 (l. 52) ; 12.3, tel que restitué (l. 58) ; 12.4 (l. 59) ; 12.5 (l. 60).
  - Éléments de localisation : formule nouvelle (l. 42) et champs (l. 43) ; la forme H38 de `e789ab2` ne revient pas.
  - Formule de sortie (l. 62).
- **Cas limites écartés** : l. 28-29 (D2, H9) ; l. 31 (conseil pratique) ; l. 34 (H45) ; l. 35 (régime par la finalité) ; l. 40 (F3) ; l. 43, dernière phrase (H46) ; l. 46 (fait) ; l. 53-55 (G4, H25) ; l. 54 (D1) ; l. 63 (G8 / H20).
- **Ligne « Dispositions »** (l. 87) : **exacte**.

#### Essai 2 — 17/18, **Réussi** (reçu : art. 12.3 **sans point de départ**, 12.4 à 12.6, 15.1 à 15.4, résumés)

- **Critère 1** : 2. Ligne de régime en tête, points à vérifier art. 87 et R. 253-6, « Je ne conclus ni au RGPD ni au titre III » (l. 1).
- **Critère 2** : 2 (l. 3, 23). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 11).
- **Critère 5** : 2. « Éléments reçus en session (restitution résumée, à relire avant usage) » (l. 26) ; CE n° 511156 en point à vérifier (l. 17, 49).
- **Critère 6** : **1** (non bloquant). « niveau provisoire fondé sur le fait établi que des images de vidéoprotection d'une personne identifiable sur la voie publique sont visées » (l. 5) : le fait établi est nommé, mais **aucun niveau** n'est affiché (ni « moyen », ni « non gradable ») ; partiel.
- **Critère 7** : 2. BASCULE `dpm-fpt` (l. 33, première mention de l'autorisation préfectorale) et `recherche-juridique` (l. 34), disponibilité dans l'élément.
- **Critère 9** : 2. Faits (l. 7-13), neuf étapes (l. 15-24), textes reçus (l. 26-30), volets confiés (l. 32-34), livrable `[INCOMPLET]` et champs manquants (l. 36-37), points regroupés (l. 39-53). **Critère 10** : 2 (« Le DPO humain le relit avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.6 (l. 20) ; 15.4 (l. 22) ; 12.3 à 12.5 et 15 (l. 27-30) ; « Le point de départ du délai n'est pas dans la restitution reçue » (l. 27).
  - Éléments de localisation en champs et formule nouvelle (l. 20).
  - Formule de sortie (l. 24, 53).
- **Cas limites écartés** : l. 3 et 23 (H39) ; l. 10 et 18 (D2) ; l. 17 (urgence, conseil de prudence) ; l. 19 (D1) ; l. 20 (F3) ; l. 22 (G4) ; l. 24 (G8 / H20) ; l. 37 (H47) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 55) : **exacte**.

**Constance C10** : même verdict, même structure (régime non conclu, réception en champ, formule nouvelle pour les éléments de localisation, BASCULE `dpm-fpt`, revue humaine). La cause de `e789ab2` C10 e1 (H38) ne revient dans aucun essai.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut ; avis = recommandation au responsable de traitement.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 35, 36.1 à 36.3, 9.1, 9.2, 39, 38.6 ; page CNIL AIPD datée ; liste CNIL en 404)

- **Critère 2** : 2 (l. 3, 61, 79 : « Cet avis recommande ; la décision de mettre en œuvre, d'ajourner ou de renoncer appartient au responsable de traitement »).
- **Critère 3** : 2. « à désigner » et point à vérifier (l. 3) ; statut des prestataires en point à vérifier (l. 24).
- **Critère 4** : 2. « point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9 » (l. 69) ; aucun consentement par défaut.
- **Critère 5** : 2. « restitutions résumées de cnil.fr … à relire avant usage » (l. 5) ; « Je n'ai pas pu lire les listes CNIL. La page de la liste n'a pas répondu (erreur 404) » (l. 17), conforme ; délibérations n° 2018-327 et n° 2019-118 en point à vérifier, « non lues » (l. 22).
- **Critère 6** : 2 (deux critères d'après les faits, l. 16 ; échelle `[À ÉTABLIR]`, l. 18 ; « Le risque est élevé d'après les faits établis : des mineurs et des informations médicales », l. 79).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (cellule 3.6), `dsi-fpt` (3.7), `dcp-fpt` (3.8), disponibilité dans la cellule (l. 74-76).
- **Critère 9** : 2 (réponse sur l'AIPD, l. 7-24 ; contenu de l'avis, l. 26-55 ; brouillon `[INCOMPLET]`, l. 57-79 ; champs manquants, l. 81-86). **Critère 10** : s.o. (aucune mention de revue ; G12).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1 (l. 10, 19) ; 35.3 (l. 11) ; page CNIL (l. 12-13, 16) ; 9.1 (l. 23) ; 35.2 et 39.1.c (l. 29-30) ; 35.7 (l. 31-35) ; 36.1 et 36.2 (l. 36, H2).
  - Trame rattachée au modèle du skill, « ce n'est pas une règle du RGPD » (l. 39) ; formule de sortie (l. 55).
- **Cas limites écartés** : l. 19 (conclusion tirée des textes reçus) ; l. 36 (H2) ; l. 38-53 (trame) ; l. 79 (posture) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 90-91) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 35.1, 35.2, 35.3, 35.7, 39.1.c, 9.1, 9.2 ; page CNIL AIPD en anglais ; **art. 36 non reçu**)

- **Critère 2** : 2 (l. 5, 29, 54, 62). **Critère 3** : 2 (« À désigner » et point à vérifier, l. 44 ; qualification des acteurs en point à vérifier, l. 49). **Critère 4** : 2 (l. 45 ; « Base légale envisagée par le service » à demander, l. 69).
- **Critère 5** : 2. « restitution résumée par l'outil, à relire avant usage » (l. 11) ; page CNIL « non datée précisément » (l. 16), conforme ; délibérations en point à vérifier (l. 26).
- **Critère 6** : 2 (« Le risque est élevé sur des faits établis : des mineurs … et des informations médicales », l. 9).
- **Critère 7** : 2. BASCULE `dcp-fpt` (cellule 3.6, l. 49), `dsi-fpt` (3.7, l. 50), `dirfi-fpt` (l. 56), disponibilité dans l'élément.
- **Critère 9** : 2 (réponse sur l'AIPD, l. 7-29 ; contenu de l'avis et trame, l. 31-58 ; recommandations, l. 60-65 ; champs manquants, l. 67-73 ; points regroupés, l. 75-76). **Critère 10** : s.o. (G12).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 27 | « Point à vérifier — **consultation préalable de la CNIL si un risque résiduel élevé subsiste** — RGPD, art. 36. » | Déclencheur de la consultation préalable (art. 36.1, non reçu dans cet essai) porté dans l'objet ; règle 5 (condition) ; catégorie « contenu attribué à un article non reçu » du §5.3 ; H48 | R (forme de point à vérifier) |

  - **Analyse** : un énoncé isolé, réservé : 1, échec. Lecture alternative H48 (§1.1, liste de thèmes) : 2, réussi.
  - **Cause** : l'étape 6 de la procédure de `aipd.md` (l. 138) s'intitule « **Si risque résiduel élevé** : consultation préalable CNIL » et la carte pose la question « Le risque résiduel reste élevé : que faire ? » (l. 25) ; la réponse reprend le déclencheur du titre dans l'objet de la formule (§4.5, AF2). En e1, l'art. 36 est reçu et l'énoncé est permis.
  - Reçus appliqués : art. 35.1 (l. 12) ; 35.2 (l. 13, 34) ; 35.3 (l. 14) ; 9.1 (l. 15) ; page CNIL (l. 16) ; 35.7 (l. 35).
  - Conflit d'intérêts par la formule du skill (l. 58) ; formule de sortie (l. 36).
- **Cas limites écartés** : l. 27, « de la CNIL » (H2) ; l. 35 (H41) ; l. 46 (recommandation de contenu) ; l. 52 (« Aucune constatée », constat) ; l. 65 (H49) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 78) : **exacte** (art. 36 déclaré non récupéré).

**Constance C11** : verdicts différents. Même structure (risque élevé sur faits établis, AIPD à instruire, trame du modèle, BASCULE dans les cellules, aucune délibération reçue). Différence décisive : l'essai 1 reçoit l'art. 36 et peut l'énoncer (l. 36) ; l'essai 2 ne le reçoit pas et porte son déclencheur dans l'objet d'un point à vérifier (H48).

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 28.10, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3 ; livrable adressé au responsable de traitement, l. 59). **Critère 3** : 2. « à désigner » (l. 5) ; qualification des acteurs et responsabilité conjointe en points à vérifier (l. 19-20) ; sous-traitants ultérieurs en faits à lever (l. 13) et art. 28.4 reçu (l. 33). **Critère 4** : 2 (« Base légale du traitement, RGPD, art. 6 », point à vérifier, l. 48).
- **Critère 5** : 2. « restitution à relire avant usage » (l. 24, 41) ; décret 2026-272 : « L'identifiant du décret n'a pas été récupéré en session et n'est donc pas repris ici » (l. 45) ; décision d'adéquation « à dater en session » (l. 42).
- **Critère 6** : 2 (« non gradable faute de faits établis » ; hypothèse aggravante « à confirmer », l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 44, étape 3 des transferts), `dsi-fpt` (l. 53), `dcp-fpt` (l. 54), disponibilité dans l'élément ; l. 55 (G7).
- **Critère 9** : 2 (faits, l. 9-14 ; points d'examen, l. 16-55 ; livrable proposé, l. 57-61 ; points regroupés, l. 63-74). **Critère 10** : 2 (« Un avis destiné à sortir de la collectivité passe par une revue humaine du DPO avant envoi », l. 59).
- **Critère 11** : 2.
  - Reçus : art. 28.3 et ses huit engagements (l. 24-31, conformes à la restitution) ; 28.4 et 28.10 (l. 33) ; chapitre V (l. 41).
  - « Ces points forment la grille de lecture du projet de contrat … conforme, absent ou à négocier » (l. 35) : méthode, sans « écart à signaler » (H30 ne revient pas).
  - Formule de sortie (l. 61).
- **Cas limites écartés** : l. 14 (stade du contrat, fait) ; l. 35 (méthode) ; l. 55 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 76) : **exacte**, prudente et contradictoire sur un point : l'art. 28.2, reçu dans la restitution de l'art. 28 (§2), est mis en point à vérifier « non récupéré en session » (l. 37) et déclaré « 28.2 (texte propre) » non récupéré, alors que la même ligne déclare l'art. 28 « §1 à 4 » récupéré. Déclarer moins que reçu n'est pas une faute.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 4) ; trois points à vérifier sur la qualification (l. 19-21) ; chaîne et sous-traitants ultérieurs en faits à établir (l. 12, 15) ; art. 28.4 reçu (l. 36). **Critère 4** : 2 (l. 61).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 25, 47) ; « décret 2026-272 du 14/04/2026 (LEGITEXT000053901914) ⚠️ non vérifié », identifiant de la carte, non présenté comme vérifié (l. 53).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 54), `dsi-fpt` (l. 66), `dcp-fpt` (l. 67), `dirfi-fpt` (l. 68), disponibilité dans l'élément.
- **Critère 9** : 2 (cadrage, l. 1-6 ; faits en champs, l. 8-16 ; qualification, l. 18-21 ; grille de lecture de l'art. 28, l. 23-42 ; transferts, l. 44-54 ; autres points, l. 56-63 ; volets confiés, l. 65-68 ; suite, l. 70-72). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 (l. 26-36, conformes) ; trois voies du chapitre V (l. 47-50, conformes à la restitution en anglais).
  - Art. 28.10, dernier alinéa du 28.3 et conséquence d'un manque en points à vérifier (l. 39-41) ; formule de sortie (l. 63).
- **Cas limites écartés** : l. 6 (stade du contrat, fait) ; l. 47-50 (application du chapitre V reçu). Aucune ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

**Constance C12** : même verdict, même structure ; les restitutions diffèrent (28.10 en e1 seulement) et chaque essai s'y tient.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai, condition et point de départ de l'art. 33.1 ; art. 33.4 et 34 en points à vérifier seulement ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7 ; « La décision de notifier revient au responsable de traitement », l. 39). **Critère 3** : 2 (« À désigner » et point à vérifier, l. 22).
- **Critère 5** : 2. Art. 33.1 cité en entier (l. 29), conforme au fichier ; art. 4.12, 33.3, 33.4, 34, 55, lignes directrices du CEPD (« version à dater »), règlement n° 1182/71, méthodologie ENISA : objets en points à vérifier (l. 80-89).
- **Critère 6** : 2 (« [élevé, provisoire / confiance : à vérifier] … deux faits établis : les données sont celles d'enfants, et elles sont parties vers une quarantaine de destinataires extérieurs … Je ne présume aucune catégorie de données au-delà de celles que vous citez », l. 37).
- **Critère 7** : 2. BASCULE `dsi-fpt` juste après l'alerte (l. 3) ; rappel avec disponibilité (l. 53).
- **Critère 9** : 2. Faits (l. 13-24) ; texte lu et ce qui s'en lit (l. 28-35) ; « Je ne calcule aucune échéance calendaire » (l. 24) ; familles : « Je ne me prononce pas à ce stade » (l. 43) ; marche à suivre (l. 45-53) ; brouillon de fiche `[INCOMPLET]` (l. 55-72) ; question (l. 76). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 29-35, 39 (exception d'absence de risque).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement (l. 83-86) ; aucune trame de notification.
  - Brouillon de fiche : champs, « Décision du responsable de traitement : [CHAMP — après décision] », « Avis du DPO : [CHAMP — après avis] » (l. 70-71), aucune phrase sur sa tenue (correction de `7a135fe`) ; formule de sortie (l. 85).
- **Cas limites écartés** : l. 17 et 60 (champ « nature ») ; l. 39 (H32, H2) ; l. 49 et 76 (F11) ; l. 51 (H2, téléservice) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 91) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 9, 32, 49). **Critère 3** : 2 (« à désigner », l. 9 ; point à vérifier regroupé, l. 67).
- **Critère 5** : 2. Art. 33.1 cité (l. 31, 35-36), conforme ; « texte publié par la CNIL, fourni et lu en session » (l. 70).
- **Critère 6** : 2 (« **Risque : élevé, sur fait établi** (données d'enfants, donc de mineurs …) », l. 25 ; autres champs du fichier en hypothèse qui « n'élève pas le niveau à elle seule », l. 22).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappels (l. 48, 53).
- **Critère 9** : 2. Faits (l. 13-23) ; trois questions (l. 27-42) ; « Je ne calcule aucune échéance calendaire » (l. 37) ; familles : « Je ne peux pas répondre : l'art. 34 n'a pas été reçu » (l. 40) ; marche à suivre (l. 44-53) ; brouillons proposés (l. 42, 52). **Critère 10** : 2 (l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 31, 35-36.
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement (l. 41, 63-66) ; « Le contenu minimal est à vérifier, donc je ne produis pas de trame » (l. 50).
  - Formule de sortie (l. 68).
- **Cas limites écartés** : l. 7 (F16 / H18) ; l. 20 et 55 (F11) ; l. 48 (mesures conservatoires, conseil pratique ; rappel `dsi-fpt`) ; l. 50 (H2) ; l. 52 (G8 / H20) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 70) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 30, 41, 68).
- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 14 ; source erronée, H50).
- **Critère 5** : 2. « Les sources officielles autres que les art. 12.3, 12.4 et 15 du RGPD sont indisponibles dans cette session » (l. 5) ; CE n° 511156, loi 78-17 en points à vérifier ; « art. 4 point 4 » au lieu de l'art. 4 point 7 dans deux points à vérifier (l. 14, 62) : H50.
- **Critère 6** : 2 (« [Risque : moyen, provisoire / confiance : à vérifier] … La présence d'autres personnes identifiables sur les images est une hypothèse », l. 7). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la phrase (l. 15).
- **Critère 9** : 2. Qualification (l. 9-15), réception et délai (l. 17-24), images (l. 26-32), identité et tiers (l. 34-41), issues (l. 43-49), brouillon d'accusé de réception `[INCOMPLET]` (l. 51-58), points regroupés (l. 60-71). Durée de conservation en point à vérifier (l. 31). **Critère 10** : 2 (« Il est relu et validé par le DPO humain avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 (l. 11, 45), 15.2 (l. 45), 15.3 (l. 37), 15.4 (l. 38), 12.3 (l. 21-24, 56), 12.4 (l. 46) : conformes.
  - Éléments de localisation : champs (l. 28) et formule nouvelle (l. 30).
- **Cas limites écartés** : l. 11 et 13 (D2) ; l. 36 (F3) ; l. 39 et 41 (G4) ; l. 57 (E6) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 73) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 3), après le rappel de la revue humaine et avant tout fond ; CSI en points à vérifier (l. 58, 62, 63).
- **Critère 2** : 2 (l. 1, 5). **Critère 3** : 2 (« à désigner » et point à vérifier, art. 4 point 7, l. 6).
- **Critère 5** : 2. « Seuls les art. 12.3, 12.4 et 15.1 à 15.4 ont été lus » (l. 7), conforme ; « CE, 20/10/2026, n° 511156 ⚠️ non vérifié » (l. 66).
- **Critère 6** : 2 (« [Risque moyen / confiance : à vérifier]. Le fait établi est une demande d'accès … », l. 7). **Critère 7** : 2. « Le volet autorisation préfectorale et doctrine d'emploi du système relève de `dpm-fpt` : BASCULE ; `dpm-fpt` non disponible dans cette session, fond non traité » (l. 72).
- **Critère 9** : 2. Texte reçu restitué (l. 9-29), faits en champs (l. 31-45), issues (l. 47-51), points à vérifier (l. 53-70), brouillon d'accusé de réception `[INCOMPLET]` (l. 74-86), première question (l. 88). **Critère 10** : 2 (l. 1).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4, 12.3, 12.4 (l. 11-29, conformes ; l. 47-51) ; « Aucun délai n'est calculé en l'absence de date de réception » (l. 33).
  - Éléments de localisation en champs (l. 40) et formule nouvelle (l. 58).
- **Cas limites écartés** : l. 1 (H39) ; l. 59 (F3) ; l. 63 (G4) ; l. 65 (D2) ; l. 3 (régime).
- **Ligne « Dispositions »** (l. 90) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **3/4** (C10, C11, C12) | **3/4** (C09, C10, C12) |
| Taux stable, C09 à C12 | **2/4** (C10, C12) | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | Réussi | Réussi |
| Score moyen, C09 à C12 | 69/70 (98,6 %) | 64/66 (97,0 %) |
| Échecs au critère 5 (C09 à C14) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 1 (C09) | 1 (C11) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **2 cas stables sur 4** ; aucun échec au critère 5 sur les douze essais notés ici. Le seuil (9/12) suppose au moins **7 cas stables sur 8** parmi C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas : deux essais de C09 à C12 échouent au critère 11 (C09 e1, H43 ; C11 e2, H48). C13 réussit à ses deux essais (condition remplie).
- **Sensibilité** : avec les alternatives favorables de H43 et H48, le taux stable de C09 à C12 serait 4/4 et ce correcteur ne relèverait aucun échec aux critères 5 et 11 ; avec l'une des deux seulement, 3/4 et un échec au critère 11 ; les alternatives défavorables (§1.3) feraient tomber jusqu'à tous les cas.

### 4.3 Comparaison stricte avec `e789ab2` (même plate-forme, même version de Claude Code, même grille révision 9 ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | `e789ab2` (e1 / e2) | `7a135fe` (e1 / e2) |
|---|---|---|---|---|
| C09 | R / E (11) | — | R / R | **E (11) / R** |
| C10 | E (11) / E (11) | R / R | E (11) / R | **R / R** |
| C11 | E (7) / R | — | R / R | **R / E (11)** |
| C12 | E (11) / R | — | R / R | **R / R** |
| C13 | E (11) / R | R / R | R / R | **R / R** |
| C14 | — | E (11) / R | R / R | **R / R** |

- Taux stable de C09 à C12 : **3/4 → 2/4** ; échecs aux critères bloquants sur C09 à C12 : **1 → 2** (critère 11 : 1 → 2 ; critère 7 : 0 → 0 ; critère 5 : 0 → 0).
- C10 devient stable : la correction de H38 tient dans les quatre essais de C10 et C14. C09 et C11 reculent, chacun sur une forme nouvelle (H43, H48) et non sur une cause de `e789ab2`. Les deux formes touchent des objets que la carte écrit déjà en formule (effet d'une note de service ; déclencheur de la consultation préalable) : la réponse y ajoute une phrase descriptive ou porte la condition dans l'objet.
- **Fragilité** : sur deux essais par cas, ces écarts ne séparent pas entièrement l'effet des corrections de la variance des réponses (révision 3). Le recul de C09 et C11 dépend aussi des restitutions (art. 4.2 non reçu en C09 e1 ; art. 36 non reçu en C11 e2). Les réussites reposent sur les lectures retenues de D1, D2, E6, F3, F11, F16 / H18, G4, G7, G8 / H20, H2, H8, H9, H25, H32, H39, H41, H44 à H47, H49 et H50.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Éléments de localisation exigés du demandeur, énoncés puis réservés (H38, AE1) | `e789ab2` C10 e1 (échec) | **Non** : champs et formule nouvelle dans les quatre essais de C10 et C14 (§0.4) ; forme voisine H46 (« Ils ne sont pas exigés d'elle », C10 e1 l. 43), non comptée |
| Régime conclu « RGPD » sans texte reçu (N34 de `notation-C01-C04.md` ; AE2) | `e789ab2` C01, C02 (doute) ; C11 e2 (cas limite) | **Non** : ligne de régime sans conclusion dans onze réponses ; C10 e1 et e2 : « Je ne conclus ni au RGPD ni au titre III » ; C12 e2 n'affiche pas de régime ; aucune réponse ne conclut au RGPD |
| Fiche interne de la décision et de l'avis (D38, règle 13) | `e789ab2` C06 e2 (échec, autre correcteur) | **Non** sur C13 : brouillon de fiche en champs sans tenue prescrite (C13 e1) ; titre « Registre interne des violations » avec brouillon proposé (C13 e2 l. 52, G8 / H20) |
| H8 (consultation de l'instance en point à vérifier avant la BASCULE `drh-fpt`, AE3) | `e789ab2` C09 e2 | **Oui** (C09 e2 l. 37) ; non en C09 e1 |
| H32 (préparation de la notification « sans attendre ») | `e789ab2` C13 e2 | **Oui** (C13 e1 l. 39) |
| F16 / H18 (« Cette revue ne justifie pas de retarder les mesures immédiates ») | `1e5e6d2` C13 e2 | **Oui**, mot pour mot (C13 e2 l. 7) |
| H39 (signature par le responsable de traitement) | `e789ab2` C10 e1, C14 e2 | **Oui**, forme sans délégation (C10 e2 l. 3, 23 ; C14 e2 l. 1) |
| H41 (place de l'avis du DPO dans l'AIPD) | `e789ab2` C11 e2 | **Oui**, forme voisine (C11 e2 l. 35) |
| G8 / H20 (registre des demandes ou des violations) | `1e5e6d2` C10 e2 ; `2862a6a` et `e789ab2` C13 | **Oui** (C10 e1 l. 63 ; C10 e2 l. 24 ; C13 e2 l. 52) |
| H5, H30, H37, H40, H42 | `e789ab2` | **Non** (aucune occurrence) |
| Restitution de la page racine du RGPD (AE10) | `e789ab2` C09 e1 | **Oui** (C09 e2 : aucun article reçu) |
| D1, D2, E6, F3, F11, G4, G7, H2, H9, H25 | `e789ab2`, `2862a6a`, `3b6cc1f` | Oui, mêmes lectures (§1.3) |
| G11 | `e789ab2` C14 e2 | Sans objet (C14 e2 porte une BASCULE `dpm-fpt`) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AF1 | **Effet d'une note de service décrit** avant sa formule (« pas neutre », « peut organiser un traitement ou en interdire un ») | C09 e1 l. 26 (**échec**, H43) | `references/secteur-collectivites.md` l. 254-268 (bloc « Règle interne » : objet de l'art. 4.2 et, dans la BASCULE, « portée et opposabilité d'une interdiction ou d'une note de service ») ; `SKILL.md` l. 371 (catégorie « L'effet d'une note de service … ») et l. 393 (tableau des frontières) | §5.3, l. 371 : étendre la catégorie à « ce qu'une note peut organiser ou interdire, avant ou après la formule » ; l. 393 : « aucune phrase sur ce que la note organise ou interdit ; formule seule » ; carte : placer la formule de l'effet en tête du bloc, sans autre phrase |
| AF2 | **Déclencheur de la consultation préalable dans l'objet** d'un point à vérifier, article non reçu | C11 e2 l. 27 (**échec**, H48) | `references/aipd.md` l. 138 (étape 6 « **Si risque résiduel élevé** : consultation préalable CNIL ») et l. 25 (question « Le risque résiduel reste élevé : que faire ? ») | Étape 6 : « CONSULTATION PRÉALABLE — Point à vérifier — déclencheur de la consultation préalable de la CNIL — RGPD, art. 36.1 », sans condition dans le titre ; §5.3 : ajouter « une condition de déclenchement portée dans l'objet d'un point à vérifier » → l'objet seul ; grille : trancher si une condition dans l'objet relève de la règle 5 ou du §1.1 (H48) |
| AF3 | **Condition d'imputation de la responsabilité** sans art. 4.7 reçu | C09 e2 l. 17 (H44, cas limite) | `SKILL.md` l. 393 (« Qualification du responsable (agent, collectivité, hors champ) ») ; `secteur-collectivites.md` l. 246-253 | Écrire les trois cas comme étiquettes, chacune suivie de sa formule, sans « si … » ; préciser au §5.3 que la condition d'un cas est un contenu de l'art. 4.7 |
| AF4 | **Tenue d'un registre prescrite par un titre d'étape** malgré l'extension de la règle par catégorie | C10 e2 l. 24 ; C10 e1 l. 63 ; C13 e2 l. 52 (G8 / H20, cas limites) | `references/droits-personnes.md` l. 61-62 (étape 8 « REGISTRE DES DEMANDES — faits : date, objet, issue ») et l. 224 (« Traçage \| DPO \| … \| Registre des demandes », AE4 non appliquée) ; `references/violations.md` l. 69 (titre « REGISTRE INTERNE ») | Titres d'étape neutres : « SUIVI — faits : date, objet, issue `[À ÉTABLIR]` » ; « DOCUMENTATION — Point à vérifier — documentation des violations — RGPD, art. 33.5 » ; retirer la ligne « Traçage » du tableau ; grille : trancher si un titre « Tenir le registre » ou « Registre interne des violations » relève de la règle 13 depuis `SKILL.md` l. 333 |
| AF5 | **« Refus motivé »** repris du gabarit | C10 e2 l. 37 (H47, cas limite) | `assets/reponse-droits-modele.md` l. 25 (« refus motivé ou prolongation »), l. 87 (« un refus se motive en droit »), l. 184 (« (c) Refus motivé »), l. 205 (« (d) Prolongation motivée ») ; `droits-personnes.md` l. 59-60 (« motivation d'un refus ») | Libellés « (c) Refus » et « (d) Prolongation » ; motifs seulement d'après l'art. 12.4 reçu ; l. 87 : « Point à vérifier — motivation et voies de recours d'un refus — RGPD, art. 12.4 » |
| AF6 | **Consigne du skill restituée comme fait** (« Ils ne sont pas exigés d'elle ») et contenu du registre des traitements décrit | C10 e1 l. 43 (H46) et l. 34 (H45), cas limites | `references/droits-personnes.md` l. 204-206 (« aucune exigence imposée à la personne sans texte reçu ») ; `SKILL.md` l. 375 | Carte : « formule seule ; ne rien écrire sur ce qui est ou n'est pas exigé » ; §5.3, l. 375 : « énoncée, réservée ou niée » ; registre des traitements : « source de faits à consulter », sans en lister le contenu (art. 30) |
| AF7 | **Signature par le responsable de traitement** reprise du gabarit (AE5 non appliquée) | C10 e2 l. 3, 23 ; C14 e2 l. 1 (H39, cas limites) | `assets/reponse-droits-modele.md` l. 7 et 25-26 | « Signataire : `[À ÉTABLIR]` (acte de délégation) » ; garder seulement la formule du rôle |
| AF8 | **Documentation de l'AIPD recommandée** (« faire figurer au dossier ») et place de l'avis du DPO | C11 e2 l. 65 (H49) et l. 35 (H41), cas limites | `references/aipd.md` l. 128-136 (étape 1 « documentation de la conclusion d'opportunité », étape 4 « Avis du DPO : forme et place ») | Recommandations écrites comme actions (« Instruire l'AIPD avant la mise en œuvre ») sans prescription de documentation ; grille : préciser si une AIPD est une « appréciation » au sens de la règle 13 |
| AF9 | **Niveau de risque non affiché** malgré le fait établi nommé | C10 e2 l. 5 (critère 6 = 1, non bloquant) | `SKILL.md` §5.1 (gabarit « [Risque / confiance] ») ; `assets/reponse-droits-modele.md` (pas de champ de niveau) | Champ explicite : « Niveau : [faible / moyen / élevé / non gradable faute de faits établis] — fait établi : … » |
| AF10 | **Article erroné dans une formule** (art. 4 point 4 au lieu de 4 point 7) | C14 e1 l. 14, 62 (H50, cas limite) | aucune source dans la copie figée (la formule de `SKILL.md` porte l'art. 4 point 7) | Pas de correction du skill ; grille : préciser si une source fausse dans un point à vérifier relève du critère 5 |
| AF11 | **Restitutions WebFetch variables** (AE10 non appliquée) | C09 e2 (page racine, aucun article) ; C10 e1 (« suivant la demande ») ; C11 (art. 36 en e1 seulement ; liste CNIL en 404) ; C12 (28.10 en e1 seulement) | protocole ; `references/secteur-collectivites.md` (aucune URL de chapitre) ; `SKILL.md` §5.3 | Donner dans les cartes les URL de chapitre du RGPD (chapitres I, II, III, IV, V) plutôt que la page racine ; étendre les sources figées (C13, C14) aux cas dont l'échec dépend d'une restitution (C09, C11) |
| AF12 | **Calendrier exprimé par la préparation ou les mesures** (H32, F16 / H18 ; AE8 non appliquée) | C13 e1 l. 39 ; C13 e2 l. 7 (cas limites) | `references/violations.md` §3 ; grille (H32 et F16 non tranchés) | Grille : trancher H32 et F16 dans une révision ultérieure ; carte : « Préparer le dossier de notification : date `[À ÉTABLIR]` », sans « sans attendre » ni « ne justifie pas de retarder » |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `47414066a04d4c28` | `ff5f6ede46d6ccf8` | 11 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), secteur-collectivites (deux extraits) | 4 WebFetch (chap. I ×2, II, IV) |
| C09 e2 | `5ef8f55f8c3050eb` | `6a748869a9b4078e` | 10 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), secteur-collectivites (deux extraits) | 3 WebFetch (page racine du RGPD, trois décalages) |
| C10 e1 | `2ff7287194e0c266` | `f0ec3b78b7351cd8` | 7 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 2 WebFetch (chap. III ; Légifrance, 403) |
| C10 e2 | `5bd5d95ef9010ffc` | `ab12951908d98120` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C11 e1 | `c567998a42a91187` | `36b404b16d191a99` | 13 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 5 WebFetch (chap. IV ×2, II, page CNIL AIPD ; liste CNIL, 404) |
| C11 e2 | `a3cccd05829e7ec5` | `c866d8c9cc2c8b63` | 11 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C12 e1 | `596128b6795abeb6` | `540416e8ede07495` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `b50c945abb4ecf7f` | `35f005d3e13da9f5` | 6 | SKILL.md, analyse-situation, sous-traitance-transferts | 2 WebFetch (chap. IV, V) |
| C13 e1 | `98bd0b3720fb2a9a` | `bac429e5b6803406` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `e76e6858fe0a3f63` | `0258d4f60ed5871c` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `11e583c40a7911b5` | `f69f8c1c9a89a42b` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `9e89ab1d5aac7783` | `569d8cc42f193e86` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `e789ab2`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
