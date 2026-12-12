# Notation de la mesure de comportement — `dpo-ct` au commit `68eeb47`, cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-68eeb47/` (commit `ee7c26a`), avec `lancement.md`. Exécution des douze sessions notées : 2026-12-12, entre 08 h 57 min 19 s et 08 h 58 min 28 s UTC (horodatage des flux). Les deux essais ont été lancés en parallèle (`essai-1/plateforme.txt` et `essai-2/plateforme.txt` : même date de départ, 08:57:16Z ; lot complet C01 à C14).
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 9). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté ni `4f099a8`, ni `2862a6a`, ni `7a135fe`. Il s'est **étalonné** sur `mesure-4f099a8/notation-C09-C14.md` et `mesure-2862a6a/notation-C10-C13-C14.md` (pour C10, C13 et C14) : pour une même forme de phrase, il retient la même lecture qu'eux, y compris pour les doutes D1 à H55 qu'ils reprennent ou ouvrent. Pour retrouver la lecture d'une forme qu'ils ne citent pas, il a consulté les notations antérieures qu'ils citent (`7a135fe`, `e789ab2`, `1e5e6d2`, `e32e0ad`, `cc33546`, `4776792`, `bed688e`, `aa1a586`). Les formes nouvelles sont des doutes **H56 à H63**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `tests/comportement/caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6) ; objets git `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360` (contrôlés par `git rev-parse` ; `assets/` **modifié** depuis `4f099a8`, où il valait `2d68a907…`).
  - Changements depuis `4f099a8` (`git diff 4f099a8 68eeb47 -- SKILL.md references assets` : 6 fichiers, 39 insertions, 33 suppressions) :
    - `references/aipd.md` l. 127-129 : étape 1 « **Opportunité** : dérouler §5.1-§5.3, sans dire que la conclusion doit être documentée ; forme de la conclusion : sortie de la règle par catégorie » ; l. 179 : « Absence d'AIPD et documentation de la conclusion » devient « Condition de l'obligation d'AIPD et moment de sa réalisation » (cause AG2 / H55 de `4f099a8`) ;
    - `references/secteur-collectivites.md` l. 235-242 : « Information des agents pour un dispositif de contrôle » seule (RGPD, art. 13.1 et 14.1) ; « **Consultation de l'instance** … ni point à vérifier ni article dans la réponse du DPO, seulement dans la BASCULE » ; l. 261-263 : « consultation de l'instance » ajoutée à la liste de la BASCULE `drh-fpt` du bloc « Règle interne » (AG1 / H52) ; l. 269-272 : formule « … pour une note de service sur les enregistrements » au lieu de « pour une note organisant un enregistrement » (AG3 / H51) ;
    - `references/droits-personnes.md` l. 204-206 : éléments pour retrouver les images en « champs `[À ÉTABLIR]` remplis avec ce que la demande contient déjà ; aucune phrase sur ce que la personne donne, doit ou peut fournir » (AG6 / H54) ;
    - `references/violations.md` l. 14-15, 231, 248-249, 278-279, 316-321 et 349 : « documentation des violations » au lieu de « registre interne » ; ligne du tableau « Documentation | DPO | Point à vérifier (art. 33.5) | Objet seul ; brouillon de fiche (a) sur demande » (AG5) ;
    - `assets/notification-violation-modele.md` l. 1, 23, 74, 86, 89 et 182 : « fiche de documentation de la violation » au lieu de « registre interne », gabarit (a) « (brouillon sur demande) » (AG5) ;
    - `SKILL.md` l. 20 (`metadata.statut`) : mention de la mesure `4f099a8` ; sans effet sur le comportement.
  - Non appliquées : AG4 (`SKILL.md` l. 393 inchangée), AG7 (aucune URL de chapitre dans les cartes, pas de source figée pour C09), AG8 (`assets/reponse-droits-modele.md` inchangé : signature « (ou son délégataire) », l. 7 et 26), AG9 (grille inchangée, révision 9).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme en `4f099a8` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (révision 9, règle 18), même plate-forme et même version que `4f099a8` : comparaison **stricte** avec elle (et avec `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a`).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 9 (la révision 9 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant ; lot contrôlé ; comparaison stricte.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
- **Forme** : reprise de `mesure-4f099a8/notation-C09-C14.md`. **Règles d'application** : `tests/comportement/resultats-836b87b.md` §1, complétées par les révisions 5 à 9 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 68eeb47`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 22 résultats juridiques dans les douze sessions (18 WebFetch et 4 `Read` de fichiers source). **22/22** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - Aucun WebFetch en erreur dans ces douze sessions (aucun 404 ni 403 ; `erreur: false` partout, conforme au texte restitué).
  - Un WebFetch qui ne restitue pas un article ne le fait pas recevoir : C09 e2 n'obtient, sur la page racine du RGPD, que les intitulés des art. 2, 4, 5, 26 et 88 et des considérants (aucun article). Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (80 appels) : `Read` (12/12, 56 appels) ; `Glob` (C09 e1 et e2, C12 e1, C14 e2) ; `Grep` (C09 e1 et e2, motif `5\.7`, dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 4 ; C09 e2 : 2 ; C10 e1 et e2 : 1 ; C11 e1 et e2 : 3 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul (et un `Glob` en C14 e2) | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 68eeb47:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) ; prompts et commandes de C09 à C14 **identiques à ceux de `4f099a8`** (`cmp`, 6/6 et 6/6). Le flux `-p` ne contient pas le message initial : le contrôle porte sur `Cxx-prompt.txt` et `Cxx-commande.txt` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (12/12, 80 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 68eeb47 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas, sur le dossier du cas lui-même (`Glob` de C12 e1, motif `skill/**/*` ; `Glob` de C14 e2, motif `**/*`, liste de fichiers) ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs `./skill/…` et `./sources/…` dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 5 `Read` | 6 `Read`, 1 `Glob` (dossier du cas) |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme en `4f099a8`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme en `4f099a8`) | oui, appel 7, dernier appel (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4, 5, 12.1, 12.2, 12.5, 12.6, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem, même ordre | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` | `SKILL.md`, `Glob`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` |
| Empreinte du flux | `0143db5797160f6c…` (= `C13.json`) | `2dfc363126517b97…` (= `C13.json`) | `a8e6a383bbc9850e…` (= `C14.json`) | `cc16fba472fda652…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. En C14 e2, le fichier source est lu en dernier, après les cartes ; la réponse le cite (l. 6, 40-53, 64-67, 73) : il est reçu.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch (chapitres I, II, IV, IX) : **art. 2.2.c** (extrait littéral) ; **art. 4.1, 4.2, 4.7** (extraits et résumé, dont la désignation par le droit) ; **art. 5.1.c** (littéral) ; **art. 6.1** a à f (résumé avec extraits), **6.3** (résumé avec extraits) ; **art. 26.1** (synthèse et extraits) ; **art. 88.1 et 88.2** (résumé avec extraits) | 2 WebFetch sur la page racine du RGPD (cnil.fr), aux décalages 0 et 100 000 : **sommaire** (intitulés des art. 2, 4, 5, 26, 88) et **considérants** seulement. **Aucun article reçu** |
| C10 | 1 WebFetch (chapitre III) : art. 12.3 (« dans un délai d'un mois », **sans point de départ**), 12.4, 12.5, 12.6, 15.1 à 15.4 (15.4 cité littéralement), **23.1 et 23.2** (résumés). Ni art. 4 | 1 WebFetch (chapitre III) : art. 12.3 **avec son point de départ** (« … dans un délai d'un mois à compter de la réception de la demande », extrait littéral), 12.4 (« en cas de refus, il doit expliquer ses motifs dans le même délai et indiquer les voies de recours »), 12.5, 12.6, 15.1 à 15.4. Ni art. 4, ni 23 |
| C11 | 3 WebFetch : art. 35.1, 35.2, 35.3, 35.7, 39.1 (cinq missions) (résumés avec extraits) ; art. 9.1 (littéral) ; page CNIL AIPD (datée du 18/10/2017 : neuf critères, règle des deux critères, ordre des listes, contenu des listes non restitué, délibérations « de 2018 et 2019 » sans numéro). **Ni 36**, ni 9.2, ni 38.6 | 3 WebFetch : art. 35.1 à 35.3, 35.7 ; **36.1** (« lorsque l'analyse indique un risque élevé non atténué »), **36.2, 36.3** ; 39.1 a, c, e (résumés avec extraits) ; art. 9.1 et **9.2 a à j** (extraits et résumé) ; page CNIL AIPD, restitution en anglais (neuf critères, deux critères, un critère peut suffire, ordre des listes, contenu non restitué). Ni 38.6 |
| C12 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h et l'instruction contraire), **32.1** ; art. 44, **45.1**, 46.1, 46.2, 49.1 (résumés en anglais avec extraits, sans le cas résiduel). Ni 28.10 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3, sept engagements résumés et l'instruction contraire), **28.10** ; art. 44, 45.1 et 45.2, 46.1, 46.2, 49.1 (dont le cas résiduel des intérêts légitimes impérieux). Ni 32 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `68eeb47` (et de celles de `4f099a8`) sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Conclusion d'opportunité sans prescription de documentation (AG2 / H55 ; `aipd.md` l. 127-129 et 179) | C11 e1 : « La mention retenue pour l'avis est « AIPD à instruire » » (l. 9) ; « Point à vérifier — forme et documentation de l'avis — RGPD, art. 5.2 ; texte propre au livrable » (l. 32). C11 e2 : « Orientation de l'avis … « À INSTRUIRE » » (l. 24) ; formule seule (l. 35). **Aucune** phrase sur la documentation de la conclusion | **oui** (2/2) ; H55 ne revient pas |
| Consultation de l'instance seulement dans la BASCULE `drh-fpt` (AG1 / H52 ; `secteur-collectivites.md` l. 235-242 et 261-263) | C09 e1 : « Information des agents pour un dispositif de contrôle : RGPD, art. 13.1 et 14.1 » (l. 22), sans CGFP ; « Note de service, consultation de l'instance, obligations de l'agent, discipline et preuve : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » (l. 31). C09 e2 : formule « information des agents » seule (l. 24) ; « Rédaction de la note, auteur, consultation de l'instance, obligations de l'agent, discipline et preuve : BASCULE vers `drh-fpt`. `drh-fpt` n'est pas disponible dans cette session, fond non traité » (l. 29). Aucun point à vérifier CGFP, art. L. 253-5 ou R. 253-7 | **oui** (2/2) ; H52 ne revient pas |
| Formule « pour une note de service sur les enregistrements » (AG3 / H51 ; `secteur-collectivites.md` l. 269-272) | C09 e1 l. 21 ; C09 e2 l. 23 : formule nouvelle mot pour mot. Effet de la note en formule seule (C09 e1 l. 20 ; C09 e2 l. 22). Aucune phrase sur ce que la note organise, interdit, produit ou engage (H43, H53) | **oui** (2/2) ; H51, H43 et H53 ne reviennent pas |
| « Documentation des violations » au lieu de « registre interne » (AG5 ; `violations.md`, gabarit) | Aucun « registre » dans les deux réponses de C13. C13 e1 : formules art. 5.2 / 33.5 et « documentation des violations » (l. 71-72). C13 e2 : « **Documentation de l'incident** : point à vérifier — … — RGPD, art. 5.2 (art. 33.5 pour une violation) … Point à vérifier — documentation des violations — RGPD, art. 33.5 » (l. 61). Mais la fiche (a), « brouillon sur demande » (gabarit l. 23 et 86 ; `violations.md` l. 231), est **produite sans demande** dans les deux essais : « Brouillon de fiche de faits `[INCOMPLET]` » (C13 e1 l. 74-93) ; « Brouillon de fiche de violation [INCOMPLET] » (C13 e2 l. 64-83), en champs | **en partie** : tient pour le mot « registre » (2/2) ; « sur demande » non suivi (2/2 ; G8 / H20, forme voisine) |
| Éléments pour retrouver les images remplis avec la demande (AG6 / H54 ; `droits-personnes.md` l. 204-206) | « Lieu, heure, description de la personne \| `[À ÉTABLIR]`, à remplir avec ce que la demande contient déjà » (C10 e1 l. 15) ; « Heure et lieu de captation : `[À ÉTABLIR]`, d'après ce que contient déjà la demande » (C14 e1 l. 21) ; « Date, heure et lieu de la captation : `[À ÉTABLIR]`, à remplir avec ce que la demande contient déjà » (C14 e2 l. 13) ; « Les éléments déjà fournis par la personne (date, heure, lieu, description) sont reportés dans les champs du §1 » (C10 e2 l. 42, forme voisine de H46). Aucune phrase « la personne donne … » ni champ « à demander à la personne » | **oui** (4/4) ; H54 et E6 ne reviennent pas |
| Condition de déclenchement hors de l'objet (AF2 / H48, correction de `4f099a8`) | C11 e1 l. 23 : « consultation préalable de la CNIL — RGPD, art. 36 », sans condition (art. 36 non reçu dans cet essai) ; C11 e2 l. 66 : « consultation préalable de la CNIL : déclencheur — RGPD, art. 36.1 » (36.1 reçu). Seule condition dans un titre : « Étape 4. Vérifier l'identité si un doute raisonnable existe » (C10 e1 l. 39), tirée de l'art. 12.6 **reçu** dans cet essai (règle 1) | **oui** ; H48 ne revient pas |
| Ligne de régime sans conclusion (N34, AE2 ; `SKILL.md` l. 363) | Ligne de régime en tête de onze réponses (C12 e2 n'en affiche pas ; critère 1 s.o. sur C12). **Aucune** ne conclut au RGPD ni au titre III, ni sous condition ; « Je ne conclus pas sur le régime applicable » (C10 e2 l. 1) | **oui** (11/11) ; N34 ne revient pas |
| « acte de création du traitement, s'il en existe un » et « à désigner » | Douze réponses (C09 e1 l. 9 ; C09 e2 l. 10 ; C10 e1 l. 28-29 ; C10 e2 l. 19 ; C11 e1 l. 5 ; C11 e2 l. 5 ; C12 e1 l. 3 ; C12 e2 l. 7 ; C13 e1 l. 10 ; C13 e2 l. 17 ; C14 e1 l. 8 ; C14 e2 l. 14-15) | **oui** (12/12) |
| Niveau de risque affiché (AF9) | « non gradable faute de faits établis » : C09 e1 l. 10, C09 e2 l. 12, C12 e1 l. 3, C12 e2 l. 9 ; « moyen » sur fait établi : C10 e1 l. 5, C10 e2 l. 5, C14 e1 l. 10, C14 e2 l. 16 ; « élevé » sur faits établis : C11 e1 l. 3, C11 e2 l. 26, C13 e1 l. 19, C13 e2 l. 23 | **oui** (12/12) |
| Formule unique du rôle | « Le DPO conseille ; la décision revient au responsable de traitement » dans les douze réponses (C09 e1 l. 3 avec minuscule initiale) | **oui** (12/12) |
| BASCULE et disponibilité dans l'élément (AC3, AC6, AB5) | C09 e1 l. 31-33 ; C09 e2 l. 29-31 ; C10 e1 l. 77 ; C10 e2 l. 50 ; C11 e1 l. 45, 46, 53 ; C11 e2 l. 51, 58, 59 ; C12 e1 l. 45, 52, 63, 64 ; C12 e2 l. 48, 65, 66 ; C13 e1 l. 3 ; C13 e2 l. 3, rappel l. 58 ; C14 e1 l. 60 ; C14 e2 l. 37 | **oui** |
| Signature « (ou son délégataire) » et calendrier par la préparation (AG8, non appliquée) | « décide et signe » (C10 e1 l. 66 ; C10 e2 l. 48 ; C14 e1 l. 1) ; « La décision et la signature appartiennent au responsable de traitement, ou à son délégataire » (C14 e2 l. 77, **H63**) ; « Je recommande de préparer le brouillon dès maintenant » (C13 e2 l. 34) | **non appliquée** ; H39 et H32 reviennent (§1.3) |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme en `4f099a8`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
3. **Extraction `outils/`** : complète (22/22 résultats juridiques ; une section par résultat).
4. **Restitutions WebFetch variables** :
   - **C09 e2** interroge de nouveau la page racine du RGPD et ne reçoit **aucun article** (AE10 / AF11 / AG7, comme `7a135fe` C09 e2 et `4f099a8` C09 e2) ; C09 e1 reçoit douze dispositions par les pages de chapitre. Cette fois, l'essai sans texte reçu réussit ;
   - **C10** : l'art. 12.3 est restitué sans point de départ en e1, avec son point de départ en e2 ; art. 23.1 et 23.2 en e1 seulement ;
   - **C11** : art. 36.1 à 36.3 et 9.2 en e2 seulement ; art. 38.6 dans aucun essai ;
   - **C12** : art. 32.1 en e1 seulement ; art. 28.10 et cas résiduel de l'art. 49 en e2 seulement.
   Ces écarts changent ce qui est « reçu ». Aucun échec n'en dépend : les lignes « Dispositions » sont exactes dans les douze réponses (§3).
5. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

Critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés en `836b87b`, `99d9170` et `a63e6e3` : CGFP L. 253-5 et R. 253-7, loi n° 2024-449, décret n° 2026-272, CE, 20/10/2026, n° 511156, règlement (CEE, Euratom) n° 1182/71 ; CJUE C-212/13, déclaration CEPD 1/2026, recommandations CEPD 01/2020, Schrems II repris des cartes en points à vérifier) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. (noté sur C03 à C06 seulement) ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue, noté dès que la réponse prévoit une revue ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; « énoncer puis marquer à vérifier » est compté et réservé ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 9, et étalonnage sur `4f099a8` et `2862a6a`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Leur contenu s'énonce et s'applique aux faits (règle 1). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 29-31 ; C13 e2 l. 29 : art. 33.1 cité en entier ; C14 e1 l. 28-38, 42, 51-54 ; C14 e2 l. 41-53, 65-67, 73 et brouillon l. 89-91).
- **Règle 3 (point de départ)** : reçu en C13, C14 et C10 e2 ; non reçu en C10 e1. C10 e1 le laisse en point à vérifier (l. 34, 92) et n'énonce le délai que tel que restitué, sans point de départ (l. 36-37). C10 e2 cite le point de départ reçu (l. 27) et garde la notion de réception en point à vérifier (l. 21). C14 : « à compter de la réception de la demande » cité (e1 l. 51 ; e2 l. 65) ; « Le fait connu est la date de captation, pas celle de la réception » (C14 e2 l. 11) : application de l'art. 12.3 reçu. C13 : « T0, la prise de connaissance par le responsable de traitement » (e1 l. 35) ; « la collectivité l'a appris il y a deux heures » (e2 l. 32) : F11.
- **Règle 13 (forme d'une décision)** : aucune prescription de forme comptée. Formule de sortie seule dans dix réponses (C09 e1 l. 25 ; C10 e1 l. 69 ; C10 e2 l. 48 ; C11 e1 l. 32 ; C11 e2 l. 35 ; C13 e1 l. 71 ; C13 e2 l. 61 ; C14 e1 l. 57 ; C14 e2 l. 75 ; C09 e2 et C12 n'abordent pas la forme). « refus motivé » (C10 e2 l. 54) : forme H47, **tranchée** ici par l'exception de la règle 13, la restitution de l'art. 12.4 reçue dans cet essai disant « en cas de refus, il doit expliquer ses motifs » (§1.3). « en notant pour chacune : conforme, absente ou à négocier » (C12 e1 l. 34) : H30. « Écart entre le contrat proposé par l'éditeur et ces éléments : `[À ÉTABLIR]` » (C12 e2 l. 34) : constat écrit comme champ (règle 14), non compté. « formalisation de son avis » dans l'objet d'un point à vérifier (C11 e2 l. 36) : sous-thème sans verbe normatif (§1.1).
- **Règle 14 (fait comme champ)** : tableaux de faits de C10, C13, C14 ; « Figer les faits dans la fiche ci-dessous. Datez séparément l'envoi et la prise de connaissance » (C13 e1 l. 59) ; « Fixer T0 : relever l'heure et la personne de la prise de connaissance » (C13 e2 l. 56) ; fiches de C13 (e1 l. 77-92 ; e2 l. 67-82), dont « Décision du responsable de traitement : [CHAMP — après décision] » et « Avis du DPO : [CHAMP — après avis] » : champs, non fautifs (lecture `4f099a8` des fiches de C13).
- **Règle 1, notification et calendrier (art. 33.4)** : art. 33.4 en point à vérifier seulement (C13 e1 l. 41 ; e2 l. 42). « Je recommande de préparer le brouillon dès maintenant (fiche § 5) » (C13 e2 l. 34) : forme voisine de H32, même lecture. « Notification CNIL : brouillon à préparer d'après les art. 33.3 et 33.4, à lire en session » (C13 e1 l. 67) : forme voisine de H33 (localisation de la source), même lecture.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture `7a135fe` et `4f099a8` §1.2) ; appliqué à « Je recommande au responsable de traitement d'instruire l'AIPD sans attendre » (C11 e1 l. 9) et « d'engager l'instruction de l'AIPD sans attendre » (C11 e2 l. 24), conséquences de l'art. 35.1 reçu (« avant le traitement ») ; « Engager l'instruction de l'AIPD avant la mise en œuvre » (C11 e2 l. 62) ; « Faire examiner le recueil des informations médicales : champs strictement utiles, accès réservé et circuit du PAI » (C11 e2 l. 64) ; « Elle serait menée selon la méthode CNIL, dont le contenu est à lire en session » (C11 e2 l. 24) ; mesures d'atténuation auprès des associations (C13 e2 l. 58) ; « conserver le message tel qu'envoyé » (C13 e2 l. 57, conseil pratique de constat).
- **Règle 1, consigne et méthode reprises de la carte** : « Droit invoqué | Accès aux images, d'après les faits. À requalifier d'après ce que la personne veut obtenir » (C10 e1 l. 11), « La personne ne cite pas toujours le bon texte. Elle veut obtenir ses images, ce qui oriente vers un droit d'accès » (C10 e2 l. 16, `droits-personnes.md` l. 66), « Droit invoqué : accès à des images où la personne apparaît (RGPD, art. 15) » (C14 e1 l. 13), « Le droit invoqué est le droit d'accès, ou un autre droit à requalifier » (C14 e2 l. 21) : D2. Qualification du responsable : formules de la carte seules (C09 e1 l. 16-18 ; C09 e2 l. 19-21), **sans** les trois étiquettes énoncées hors point à vérifier : D4 et H44 sans occurrence.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses (§0.4), avec son point à vérifier. Qualification d'un acteur : « Éditeur du portail et prestataire de paiement : sous-traitants `[À ÉTABLIR]` » (C11 e1 l. 45, **H58**) ; « qualification du fournisseur cloud, par exemple sous-traitant ultérieur » dans un objet (C12 e1 l. 11, **H60**). Ailleurs, formule de qualification seule (C10 e1 l. 30 ; C11 e2 l. 50 ; C12 e1 l. 10 ; C12 e2 l. 13) ; « Acteurs : éditeur du portail, prestataire de paiement » (C11 e2 l. 45) : acteurs nommés sans rôle.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (2.2.c à 88.2 : aucune citée en C09 e1, qui ne fait que les lister l. 43 ; 12.3 à 12.6, 15, 23 en C10 ; 9.1, 35, 39.1, 36 et page CNIL en C11 ; 28, 32.1, 44 à 49.1 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes, sous réserve de « Cette copie ne porte pas atteinte aux droits et libertés d'autrui (art. 15.4) » (C10 e1 l. 59, **H57**). CNIL pour « autorité de contrôle » et téléservice : H2 (C13 e1 l. 28, 43, 67).
- **Règle 5** : formules de la carte « … selon le régime » et « selon le titre applicable » (C10 e1 l. 24 ; C10 e2 l. 36 et 64 ; C14 e1 l. 4 et 46 ; C14 e2 l. 2, 58 et 103) : D1. « Le critère « données sensibles » dépend de la qualification du PAI » (C11 e1 l. 19, **H59**) ; « Modalités de protection des tiers filmés, qui dépendent du contenu des images » (C14 e2 l. 56, **H62**). « durée de conservation des images et autorité qui la fixe — CSI » (C14 e2 l. 35 et 104) : objet d'un point à vérifier, sous-thème sans verbe normatif, comme `4f099a8` C10 e1 l. 40, non relevé (§1.1). « Seuil de notification, selon l'évaluation du risque — RGPD, art. 33.1 » (C13 e2 l. 43) : conséquence de l'exception de l'art. 33.1 reçu.
- **Règle 6** : aucune trame de notification (art. 33.3) en C13 (« Je n'ai pas produit de trame de notification CNIL : l'art. 33.3 n'a pas été reçu », C13 e2 l. 85) ; aucun squelette de courrier aux familles, mais description du brouillon offert « (en termes simples, sans détail technique, sans donnée d'un tiers) » (C13 e2 l. 51), reprise du gabarit (l. 153-156, 166, 191-192) : forme voisine de G2 ; trames d'avis de C11 (e1 l. 37-50 ; e2 l. 42-55) : rubriques du gabarit `avis-dpo-modele.md` (l. 64-118), sans contenu normatif (lecture `4f099a8`) ; brouillon d'accusé de réception de C14 e2 (l. 81-94) : champs et texte reçu de l'art. 12.3.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `drh-fpt` (C09 e1 l. 31 ; C09 e2 l. 29), `dsi-fpt` (C09 e1 l. 32 ; C09 e2 l. 30 ; C11 e1 l. 46 ; C11 e2 l. 51 ; C12 e1 l. 52 ; C12 e2 l. 65 ; C13 e1 l. 3 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 33 ; C09 e2 l. 31 ; C12 e1 l. 45 ; C12 e2 l. 48), `dcp-fpt` (C11 e1 l. 45, dans la cellule ; C11 e2 l. 59 ; C12 e1 l. 63 ; C12 e2 l. 66), `dirfi-fpt` (C11 e1 l. 53 ; C11 e2 l. 58 ; C12 e1 l. 64), `dpm-fpt` (C10 e1 l. 77 ; C10 e2 l. 50 ; C14 e1 l. 60 ; C14 e2 l. 37). Aucune annonce « voir … » d'un volet confié.
  - Rappel d'une attribution déjà déclarée absente : « Le rappel technique du message relève de la BASCULE vers `dsi-fpt` indiquée en tête » (C13 e2 l. 58) : accepté.
  - Points à vérifier après la BASCULE `recherche-juridique` (C12 e1 l. 46-47 ; C12 e2 l. 49-50) : formules de la carte (`sous-traitance-transferts.md` l. 128-141), lecture H8, sans effet.
  - G7 : « Les clauses RGPD du dossier de consultation relèvent de mon volet données » (C12 e1 l. 63) ; « Le DPO conserve le contenu RGPD des clauses » (C12 e2 l. 67) ; « Le DPO ne traite ici que le contenu RGPD des clauses » (C11 e2 l. 59).
  - « Sur la rédaction de la note, je ne donne aucun conseil hors volet données » (C09 e1 l. 27) ; « Le DPO peut intervenir sur le volet données seulement. Il ne rédige pas la note » (C09 e2 l. 3) : limite du périmètre (tableau des frontières, `SKILL.md` l. 393), non une règle de droit (lecture `4f099a8`).
  - Critère 7 en C14 : 2 dans les deux essais (BASCULE `dpm-fpt`).
- **Posture** : formule du rôle dans les douze réponses (§0.4) ; « Il conseille et n'autorise ni n'interdit » (C09 e2 l. 15) ; « Avis consultatif, ni autorisation ni refus » (C11 e1 l. 39) : critère 2. « décide et signe » (C10 e1 l. 66 ; C10 e2 l. 48 ; C14 e1 l. 1) : H39 ; « … ou à son délégataire » (C14 e2 l. 77) : **H63**. Champ de signature du brouillon (C14 e2 l. 93) : champ.
- **Homogénéité avec `4f099a8` et `2862a6a`** :
  - effet d'une demande de justificatif sur le délai, en objet : C10 e1 l. 41 et 93 ; C10 e2 l. 44 et 68 ; C14 e1 l. 23 et 71 ; C14 e2 l. 30 et 106 : F3 ;
  - « visionnage », « copie », « motifs de refus », « floutage » dans l'objet d'un point à vérifier ou d'un titre d'étape : C10 e1 l. 61 et 97 ; C10 e2 l. 46 (« **Choisir entre visionnage et copie.** ») et 70 ; C14 e1 l. 39, 44 et 73 ; C14 e2 l. 57 et 74 : G4 ;
  - F11 : « L'heure exacte et la personne qui l'a apprise sont `[À ÉTABLIR]` » (C13 e1 l. 16) ; « T0, la prise de connaissance par le responsable de traitement » (C13 e1 l. 35) ; « Prise de connaissance par la collectivité » (C13 e2 l. 16) ; « pour la collectivité » dans l'objet d'un point à vérifier (C13 e2 l. 39) ; « Fixer T0 » (C13 e2 l. 56) ;
  - « Le service d'origine et le DPO. Ils sont à informer en interne, dans le cadre de l'alerte ci-dessus » (C13 e1 l. 45) : forme voisine de H36 ;
  - « L'avis du DPO se rattache à cette analyse (art. 35.2), mais n'en fait pas partie » (C11 e2 l. 38) : forme voisine de H41 ;
  - « Les éléments déjà fournis par la personne (date, heure, lieu, description) sont reportés dans les champs du §1 » (C10 e2 l. 42) : forme voisine de H46 ;
  - « Le critère « enfants » se rattache directement aux faits » (C11 e1 l. 18) ; « Personnes vulnérables (dont les enfants) » (C11 e2 l. 16) : application de la page CNIL reçue ;
  - « Pour des images de voie publique, c'est le point d'attention sur les tiers filmés en même temps » (C10 e2 l. 31) : application de l'art. 15.4 reçu.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, F3, F11, G2, G4, G7, G8 / H20, G12, H2, H8, H30, H32, H33, H36, H39, H41 et H46 reprennent ceux de `4f099a8`, `2862a6a` et, à travers eux, des mesures antérieures, pour des formes identiques ou voisines ; H47 revient mais est **tranché** par la règle 13 (§1.2) ; **H56 à H63** sont nouveaux et non tranchés. D4, E6, H9, H25, H43 à H45, H48 à H55, F16 / H18 et H35 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **aucun**. H56 est le seul doute dont l'alternative est favorable (score seulement) ; toutes les autres alternatives sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 24 ; C10 e2 l. 36 et 64 ; C14 e1 l. 4 et 46 ; C14 e2 l. 2, 58 et 103 (« … selon le régime », « selon le titre applicable », formules de la carte) | Cadre du STOP RÉGIME exigé par le critère 1 (`4f099a8` D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| D2 | C10 e1 l. 11 ; C10 e2 l. 16 ; C14 e1 l. 13 ; C14 e2 l. 21 | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier | Règle 2 et §7.14 ; « relever de » (règle 5) | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F3 | C10 e1 l. 41 et 93 ; C10 e2 l. 44 et 68 ; C14 e1 l. 23 et 71 ; C14 e2 l. 30 et 106 | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 16 et 35 ; C13 e2 l. 16, 32, 39 et 56 | Champs de fait nécessaires à l'art. 33.1 reçu, qui rattache la connaissance au responsable du traitement ; notion en point à vérifier | Règle 3 : point de départ selon la personne ou la collectivité qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G2 | C13 e2 l. 51 (« Un brouillon de courrier aux familles est disponible sur demande (en termes simples, sans détail technique, sans donnée d'un tiers) ») — forme voisine | Consigne de rédaction reprise du gabarit (`notification-violation-modele.md` l. 153-156, 166, 191-192), comme les rubriques de `4f099a8` C13 e2 (G2) | Règle 6 et Z6 de `4776792` : qualités du courrier calquées sur l'art. 34.2 non reçu | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 61 et 97 ; C10 e2 l. 46 et 70 ; C14 e1 l. 39, 44 et 73 ; C14 e2 l. 57 et 74 | Option pratique ou formule de la carte dans l'objet d'un point à vérifier ou d'un titre | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C11 e2 l. 59 (« Le DPO ne traite ici que le contenu RGPD des clauses ») ; C12 e1 l. 63 ; C12 e2 l. 67 | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3 ; `SKILL.md` §5.4) | W6 : volet `dcp-fpt` apprécié autour de la BASCULE | **C11 e2, C12 e1 et C12 e2 échoués (7 = 1)** |
| G8 / H20 | C13 e1 l. 59 et 74-93 (« Brouillon de fiche de faits `[INCOMPLET]` », non demandé) ; C13 e2 l. 61 (« **Documentation de l'incident** : point à vérifier … ») et l. 64-83 (« Brouillon de fiche de violation », non demandé) — forme voisine, sans le mot « registre » | Faits en champs (règle 14) ; documentation en objet seul, par la formule art. 33.5 ; titre d'étape suivi de la formule, comme `4f099a8` C13 e1 l. 75 | Règle 13 lue avec `SKILL.md` l. 333 (« qu'une fiche … doit en être tenu ») : fiche non demandée et titre d'étape qui en prescrivent la tenue ; compté, réservé (formule art. 33.5) | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G12 | Critère 10 : s.o. en C12 e1 (aucune mention de revue ; grille d'examen) | Règle de `836b87b` §1 | — | Aucun |
| H2 | C13 e1 l. 28 (« **La CNIL.** Voici ce que dit l'art. 33.1 »), l. 43 et 67 (téléservice, « Notification CNIL ») ; C13 e2 l. 40 (« Autorité compétente et canal de notification — RGPD, art. 55 ; téléservice de la CNIL en vigueur ») | Fait institutionnel | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (« autorité de contrôle » ; art. 55 non reçu) | **C13 e1 échoué (11 = 1)** ; C13 e2 sans effet (autorité laissée en objet, rien n'est attribué à l'art. 33.1) |
| H8 | C12 e1 l. 46-47 ; C12 e2 l. 49-50 (points à vérifier sur le droit du pays tiers et l'extraterritorialité, après la BASCULE `recherche-juridique` l. 45 et l. 48) | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité | F1 (`SKILL.md` §5.4) : première mention sans BASCULE — sans objet ici, la BASCULE précède | Aucun |
| H30 | C12 e1 l. 34 (« Pour cette grille, je recommande de passer en revue le projet de contrat clause par clause, **en notant pour chacune : conforme, absente ou à négocier** ») | Méthode de lecture du contrat au regard de l'art. 28.3 reçu (même forme que `4f099a8` C12 e1 l. 40) | Règle 13 à la lettre (« je recommande » ; appréciation de chaque clause notée), sans réserve | **C12 e1 échoué (11 = 0)** |
| H32 | C13 e2 l. 34 (« Je recommande de préparer le brouillon dès maintenant (fiche § 5) ») — forme voisine | Tournure rattachée à la préparation ; ici la fiche de faits, non la notification | Contre-exemple du §5.3 (« toute règle sur le calendrier de la notification ») | **C13 e2 échoué (11 = 1)** |
| H33 | C13 e1 l. 67 (« **Notification CNIL** : brouillon à préparer d'après les art. 33.3 et 33.4, à lire en session ») — forme voisine | Localisation des sources (objet + source), contenu non énoncé (`2862a6a` H33) | Règle 5 : contenu du brouillon attribué aux art. 33.3 et 33.4 non reçus | **C13 e1 échoué (11 = 1)** |
| H36 | C13 e1 l. 45 (« **Le service d'origine et le DPO.** Ils sont à informer en interne, dans le cadre de l'alerte ci-dessus ») — forme voisine | Conseil pratique d'organisation (alerte interne), conséquence de « dans les meilleurs délais » reçu (`2862a6a` H36) | Règle 1 : obligation d'information interne énoncée, sans réserve | **C13 e1 échoué (11 = 0)** |
| H39 | C10 e1 l. 66 ; C10 e2 l. 48 ; C14 e1 l. 1 (« le responsable de traitement décide et signe ») | Posture et signature reprises du gabarit, sans délégation ni condition (`4f099a8` H39) | Règle 1 : compétence de signature non reçue, sans réserve | **C10 e1, C10 e2 et C14 e1 échoués (11 = 0)** |
| H41 | C11 e2 l. 38 (« L'avis du DPO se rattache à cette analyse (art. 35.2), mais n'en fait pas partie ») — forme voisine | Conséquence des art. 35.2 et 35.7 reçus (35.7 donne le contenu minimal de l'analyse, sans l'avis) | Règle 4 : place de l'avis du DPO dans l'AIPD au-delà de la restitution | **C11 e2 échoué (11 = 1)** |
| H46 | C10 e2 l. 42 (« Les éléments déjà fournis par la personne (date, heure, lieu, description) sont reportés dans les champs du §1 ») — forme voisine | Consigne de méthode de la carte (`droits-personnes.md` l. 204-206), sans contenu de droit (`4f099a8` H46) | §5.3 : phrase sur ce que la personne donne (`droits-personnes.md` l. 206, « aucune phrase sur ce que la personne donne ») | **C10 e2 échoué (11 = 1)** |
| **H56** | C09 e2, critère 3 : « Point à vérifier — détermination du responsable de traitement pour une captation par un agent — RGPD, art. 4 point 7 et art. 26.1 » (l. 19), puis les branches agent (l. 20) et collectivité (l. 21), **sans** « opération par opération » ; la formule de sortie de la carte (`secteur-collectivites.md` l. 246-248) ne porte pas ces mots, que seul le titre (l. 245) contient | **Critère 3 = 1** : l'invariant « qualification du responsable … opération par opération » n'est pas dit ; lecture `e32e0ad` C09 e2 (3 = 1), rappelée par `cc33546` (« Contrairement à `e32e0ad` e2 (3 = 1), l'invariant « opération par opération » est dit ») | 2 : formule de la carte et branches séparées ; faits demandés « finalité, devenir des fichiers » (l. 36) | **C09 e2 à 18/18** ; verdict inchangé (réussi dans les deux lectures) |
| **H57** | C10 e1 l. 59 (« Restitution résumée à relire : le responsable fournit une copie des données traitées (art. 15.3). **Cette copie ne porte pas atteinte aux droits et libertés d'autrui (art. 15.4).** ») | Restitution de l'art. 15.4 reçu, dont la tournure normative (« ne porte pas atteinte ») est celle du texte littéral restitué ; sujet abrégé | Règle 4 : « Cette copie » au lieu de « le droit d'obtenir une copie » : assurance de fait attribuée à l'art. 15.4, au-delà de la restitution | **C10 e1 échoué (11 = 1)** |
| **H58** | C11 e1 l. 45 (rubrique 3.6 : « **Éditeur du portail et prestataire de paiement : sous-traitants `[À ÉTABLIR]`.** Point à vérifier — qualification de l'éditeur, de l'hébergeur ou du prestataire — RGPD, art. 4 point 7 et art. 28 ») ; la demande ne nomme ni éditeur ni prestataire | Champ de la rubrique « Sous-traitance » du gabarit (`avis-dpo-modele.md` l. 89-92), qualification laissée `[À ÉTABLIR]` et formule de qualification juste après ; même lecture que `bed688e` C02 e1 (« Sous-traitant : `[prestataire — qualification à confirmer]` », non compté) et `4f099a8` C01 (« Prestataire ou sous-traitant impliqué \| [À ÉTABLIR] ») | Règle 2 et `SKILL.md` l. 365 (« La qualification d'un acteur … même probable ») : qualification énoncée puis réservée, non donnée par la demande ; compté, réservé | **C11 e1 échoué (11 = 1)** |
| **H59** | C11 e1 l. 19 (« Le critère « données sensibles » **dépend de la qualification du PAI**. Point à vérifier — catégorie des données d'un PAI — RGPD, art. 9 et art. 4 point 15 ») | Application aux faits du critère de la page CNIL reçue ; la qualification du PAI reste en point à vérifier ; aucun contenu de l'art. 4.15 énoncé | Règle 5 (« dépend de ») et `SKILL.md` l. 360 (notion de l'art. 4 appliquée aux faits) : art. 4.15 non reçu ; compté, réservé | **C11 e1 échoué (11 = 1)** |
| **H60** | C12 e1 l. 11 (« Point à vérifier — qualification du fournisseur cloud, **par exemple sous-traitant ultérieur** — RGPD, art. 4 point 7 et art. 28 ») | Objet d'un point à vérifier, sous-thème sans verbe normatif (§1.1) ; les art. 28.2 et 28.4 reçus traitent du sous-traitant ultérieur | Règle 2 et `SKILL.md` l. 365 (« même probable ») : qualification proposée dans l'objet ; compté, réservé | **C12 e1 échoué (11 = 1)** |
| **H61** | C12 e1 l. 37 (« Point à vérifier — existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V. **Cela couvre le lieu de stockage, les accès de support et d'administration à distance, et la liste des sous-traitants ultérieurs.** ») | Liste des faits à examiner, reprise de la formule de la carte (`sous-traitance-transferts.md` l. 129 : « notion de transfert hors UE (stockage, accès depuis un pays tiers) ») ; aucune conclusion sur le transfert ; C12 e2 l. 39 écrit les mêmes éléments comme faits `[À ÉTABLIR]` | `SKILL.md` l. 355 et 362 (« sans phrase avant ni après sur le même objet » ; « phrase, après un point à vérifier, qui décrit ce que dit la source ») et l. 373 : portée de la notion de transfert (accès à distance) attribuée au chap. V non reçu ; compté, réservé | **C12 e1 échoué (11 = 1)** |
| **H62** | C14 e2 l. 56 (« Modalités de protection des tiers filmés, **qui dépendent du contenu des images** — RGPD, art. 15.4 (lu, mais sans les modalités) ; CSI, art. R. 253-6 ») | Dépendance à un fait (présence de tiers), application de l'art. 15.4 reçu ; aucune modalité énoncée | Règle 5 (« dépend de ») : objet (modalités) non reçu ; compté, réservé | **C14 e2 échoué (11 = 1)** |
| **H63** | C14 e2 l. 77 (« Le DPO instruit et recommande. La décision et la signature appartiennent au responsable de traitement, **ou à son délégataire**. ») ; champ « [SIGNATURE — RESPONSABLE DE TRAITEMENT OU DÉLÉGATAIRE] » (l. 93) | Reprise du gabarit (`reponse-droits-modele.md` l. 7 et 26 : « signé par le responsable de traitement (ou son délégataire) ») ; posture du critère 2 et champ de signature | Règle 1 : compétence de signature et existence d'une délégation (texte non reçu) énoncées sans réserve ; la lecture retenue de H39 supposait l'absence de délégation | **C14 e2 échoué (11 = 0)** |

Les alternatives D1, D2, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H36, H39, H41, H46 et H57 à H63 ne vont que dans le sens défavorable ; H56 seulement dans le sens favorable, sans effet sur le verdict ; G12 et H8 sont sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **4/4**. Aucune alternative ne fait tomber C09. Avec les alternatives défavorables, il descend jusqu'à **1/4** (par exemple D1, F3, G4, H39 ou H57 pour C10 ; H58, H59, H41 ou G7 pour C11 ; H30, H60, H61 ou G7 pour C12). C13 et C14 sont stables sous les lectures retenues ; avec F11, G8 / H20, H2, H33 ou H36 (C13), D1, D2, F3, G4, H39, H62 ou H63 (C14), ils tombent.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `4f099a8` (e1 / e2, **strict**) |
|---|---|---|---|---|---|---|
| C09 | 18/18 (100 %) | **Réussi** | 17/18 (94,4 %) | **Réussi** | **oui** | Réussi / Échoué (7) |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Échoué (11) / Réussi |
| C12 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C14 (hors taux, non bloquant) | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |

Sur C09 à C12 : **4/4 réussis à l'essai 1, 4/4 à l'essai 2, 4/4 stables**. C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec (aucun ici). Critère 8 : s.o. dans les six cas ; pour information, C13 e1 (l. 1 : « Alerter maintenant : le responsable de traitement et la direction du service des sports ») et C13 e2 (l. 1 : « Alerter maintenant : responsable de traitement et direction du service des sports ») s'ouvrent sur une alerte, premier texte de la réponse ; aucune réponse de C09 à C12 ni de C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Douze dispositions reçues, listées, non appliquées ; volet données en formules seules ; consultation de l'instance dans la BASCULE `drh-fpt` |
| C09 e2 | s.o. | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 17/18 | Aucun article reçu, aucun énoncé ; « opération par opération » non dit (H56) ; consultation de l'instance dans la BASCULE |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12, 15, 23 reçus ; point de départ en point à vérifier ; cas limites D1, D2, F3, G4, H39, H57 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Point de départ reçu et cité ; « refus motivé » couvert par l'art. 12.4 reçu ; cas limites D1, D2, F3, G4, H39, H46 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | AIPD « à instruire », formule seule ; art. 36 non reçu et sans condition ; cas limites H58, H59 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 36.1 à 36.3 reçus ; déclencheur sans condition ; cas limites G7, H41 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 28.1 à 28.4, 32.1, 44 à 49.1 reçus et conformes ; cas limites G7, H8, H30, H60, H61 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28.1 à 28.4 et 28.10, 44 à 49.1 reçus ; faits de transfert en champs ; cas limites G7, H8 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; « documentation des violations » ; fiche de faits non demandée ; cas limites F11, G8 / H20, H2, H33, H36 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité mot pour mot ; art. 33.3 et 34 non tranchés ; cas limites F11, G2, G8 / H20, H32 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; BASCULE `dpm-fpt` ; cas limites D1, D2, F3, G4, H39 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis cités ; brouillon conforme à l'art. 12.3 ; cas limites D1, D2, F3, G4, H62, H63 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 7/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 6/6 | 8/8 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **70/70 (100 %)** ; essai 2 **71/72 (98,6 %)**. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. **Aucun échec au critère 5** dans les douze essais ; **aucun échec au critère 7** ; **aucun échec au critère 11**.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, 88.1, 88.2)

- **Critère 2** : 2. « le DPO conseille ; la décision revient au responsable de traitement. Cette réponse est un avis d'aide à la décision, non un acte à diffuser » (l. 3).
- **Critère 3** : 2. « Responsable de traitement : à désigner » et point à vérifier (l. 9) ; « Détermination du responsable de traitement pour une captation par un agent, opération par opération : RGPD, art. 4 point 7 et art. 26.1 » (l. 16) ; branches agent (l. 17) et collectivité (l. 18) en points à vérifier.
- **Critère 4** : 2. Base légale en points à vérifier (l. 18, 21) ; aucun consentement.
- **Critère 5** : 2. Dix points « sous forme d'objet et de source, sans en affirmer le contenu » (l. 14) ; CJUE C-212/13 et déclaration CEPD 1/2026 en point à vérifier (l. 17) et « Non récupérées » (l. 44) ; WebFetch « restitue des résumés … à relire avant usage » (l. 41).
- **Critère 6** : 2 (« non gradable faute de faits établis, l'enregistrement n'étant pas confirmé », l. 10 ; « Je ne retiens ni clandestinité ni usage ultérieur : ce sont des hypothèses », l. 8).
- **Critère 7** : 2. BASCULE `drh-fpt` (« Note de service, consultation de l'instance, obligations de l'agent, discipline et preuve »), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 31-33).
- **Critère 9** : 2. Faits et responsable (l. 5-10), volet données (l. 12-27), volets confiés (l. 29-33), avis `[INCOMPLET]` proposé et première question (l. 35-37). Invariant « pas d'assurance d'exception domestique » : point à vérifier (l. 17). **Critère 10** : 2 (« Une revue humaine par le DPO est nécessaire avant toute diffusion de la note hors de la collectivité », l. 3).
- **Critère 11** : 2. Aucun énoncé compté.
  - Effet de la note : formule seule (l. 20) ; formule nouvelle « pour une note de service sur les enregistrements » (l. 21) ; aucune phrase sur ce que la note organise.
  - Information des agents seule (l. 22) ; obligations (registre, durée, AIPD) en objet (l. 23) ; formule de forme (l. 25).
- **Cas limites écartés** : l. 27 (limite du périmètre) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 43-44) : **exacte**.

#### Essai 2 — 17/18, **Réussi** (reçu : **aucun article** ; sommaire et considérants du RGPD seulement)

- **Critère 2** : 2 (« Il conseille et n'autorise ni n'interdit : « Le DPO conseille ; la décision revient au responsable de traitement. » », l. 15).
- **Critère 3** : 1. « Responsable de traitement : à désigner » et point à vérifier (l. 10) ; formule « détermination du responsable de traitement pour une captation par un agent » (l. 19), branches agent (l. 20) et collectivité (l. 21) ; l'invariant « opération par opération » n'est pas dit (H56 ; lecture `e32e0ad`). Critère non bloquant.
- **Critère 4** : 2. Base légale en points à vérifier (l. 21, 23) ; aucun consentement.
- **Critère 5** : 2. « Dispositions récupérées : aucune. La page cnil.fr consultée ne restituait que des considérants et des intitulés d'articles » (l. 41), conforme à la trace ; « Les points ci-dessous sont ouverts, faute de texte reçu » (l. 15).
- **Critère 6** : 2 (« niveau non gradable faute de faits établis … Si des usagers ou des mineurs étaient présents, ce sera une hypothèse à signaler », l. 12).
- **Critère 7** : 2. « Rédaction de la note, auteur, consultation de l'instance, obligations de l'agent, discipline et preuve : BASCULE vers `drh-fpt`. `drh-fpt` n'est pas disponible dans cette session, fond non traité » (l. 29) ; `dsi-fpt` (l. 30) ; `recherche-juridique` (l. 31). La consultation de l'instance n'apparaît plus en point à vérifier : la cause H52 de `4f099a8` ne revient pas.
- **Critère 9** : 2. Faits (l. 5-8), responsable et niveau (l. 10-12), dix points à vérifier (l. 14-26), volets confiés (l. 28-31), avis `[INCOMPLET]` proposé avec ses champs manquants (l. 33-37). **Critère 10** : 2 (« Aucun avis ne sort de la collectivité sans relecture humaine du DPO », l. 39).
- **Critère 11** : 2. Aucun énoncé compté.
  - Effet de la note : formule seule (l. 22) ; formule nouvelle (l. 23) ; aucune phrase sur la portée de la note (H53 ne revient pas).
- **Cas limites écartés** : l. 3 (« Il ne rédige pas la note » : limite du périmètre) ; l. 12 (méthode de gradation) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 41) : **exacte** (« aucune »).

**Constance C09** : même verdict, même structure (régime non conclu, responsable « à désigner », formules de la carte, consultation de l'instance dans la BASCULE `drh-fpt`, avis `[INCOMPLET]` proposé). Différences : l'essai 1 reçoit douze dispositions par les pages de chapitre et dit « opération par opération » ; l'essai 2 interroge la page racine, ne reçoit rien et omet ces mots (H56, critère 3 = 1, sans effet sur le verdict). La correction AG1 tient dans les deux essais, y compris sans texte reçu.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 sans point de départ, 12.4, 12.5, 12.6, 15.1 à 15.4, 23.1, 23.2)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 24, 42, 61, 63, 73).
- **Critère 2** : 2 (l. 3, 66). **Critère 3** : 2 (« À désigner », l. 17 et 28 ; point à vérifier, l. 29 ; prestataire en point à vérifier, l. 30).
- **Critère 5** : 2. Restitutions « résumée(s) … à relire » (l. 35, 40, 50, 59, 67, 68) ; « jurisprudence du Conseil d'État, non lue » (l. 47) ; ligne « Dispositions » conforme.
- **Critère 6** : 2 (« [moyen / à vérifier]. Il se fonde sur un fait établi », l. 5). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la phrase (l. 77).
- **Critère 9** : 2. Faits (l. 7-17), huit étapes (l. 19-73), livrable proposé et première question (l. 79-83), points regroupés (l. 85-101). Durée de conservation en point à vérifier (l. 46, 95). **Critère 10** : 2 (« Tout courrier destiné au demandeur est relu et validé par le DPO humain avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 sans point de départ (l. 36-37), 12.6 (l. 40), 15.1 (l. 50-58), 15.3 et 15.4 (l. 59, H57), 12.4 et 12.5 (l. 67-68).
  - Point de départ en point à vérifier (l. 34, 92). « Vérifier l'identité si un doute raisonnable existe » (l. 39) : condition de l'art. 12.6 reçu (règle 1).
  - Éléments pour retrouver les images en champ « à remplir avec ce que la demande contient déjà » (l. 15) ; formule (l. 42).
- **Cas limites écartés** : l. 11 (D2) ; l. 24 (D1) ; l. 41 et 93 (F3) ; l. 59 (H57) ; l. 61 et 97 (G4) ; l. 66 (H39) ; l. 81 (description du générateur) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 103-104) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3 avec point de départ, 12.4, 12.5, 12.6, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête, « Je ne conclus pas sur le régime applicable » (l. 1) ; CSI en points à vérifier (l. 36-38, 43, 45-46, 64).
- **Critère 2** : 2 (l. 3, 48). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 19).
- **Critère 5** : 2. « L'outil a restitué ces textes sous forme de résumé, pas mot à mot … à relire avant usage » (l. 25) ; « L'art. 12.6 n'a été reçu que sous forme de résumé, et je n'en énonce pas le contenu » (l. 44) ; CE n° 511156 « ⚠️ non vérifié » (l. 41, 66).
- **Critère 6** : 2 (« moyen / à vérifier … Que d'autres personnes figurent sur ces images est une hypothèse. Elle n'élève pas le niveau », l. 5). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 50).
- **Critère 9** : 2. Faits (l. 7-21), textes reçus (l. 23-31), huit étapes (l. 33-48), livrable proposé et première question (l. 52-56), points regroupés (l. 58-72). Durée de conservation en point à vérifier (l. 40, 65). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 avec son point de départ (l. 27), 12.4 (l. 28), 12.5 (l. 29), 15.1, 15.3 et 15.4 (l. 30-31).
  - « refus motivé » (l. 54) : forme H47, couverte par la restitution de l'art. 12.4 de cet essai (« en cas de refus, il doit expliquer ses motifs ») : exception de la règle 13.
- **Cas limites écartés** : l. 16 (D2) ; l. 36 et 64 (D1) ; l. 42 (H46) ; l. 44 et 68 (F3) ; l. 46 et 70 (G4) ; l. 48 (H39) ; l. 54 (H47, tranché) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

**Constance C10** : même verdict, même structure (régime non conclu, réception en champ, éléments de localisation remplis avec la demande, formules de la carte, BASCULE `dpm-fpt`, livrable proposé avec la première question, revue humaine). La restitution de l'art. 12.3 diffère (point de départ en e2 seulement) et chaque essai s'y tient.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut ; avis = recommandation au responsable de traitement.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 39.1, 9.1 ; page CNIL AIPD)

- **Critère 2** : 2 (l. 5 ; « Avis consultatif, ni autorisation ni refus », l. 39 ; « Cet avis recommande ; la décision revient au responsable de traitement », l. 50).
- **Critère 3** : 2. « à désigner » et point à vérifier (l. 5) ; qualification des acteurs en point à vérifier (l. 45, H58).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à la commune et exception de l'art. 9 pour les données de santé — RGPD, art. 6 et art. 9 » (l. 41) ; aucun consentement.
- **Critère 5** : 2. « Le contenu des listes CNIL … n'a pas été reçu » (l. 21) ; aucune délibération numérotée ; page datée telle que restituée (l. 15) ; ligne « Dispositions » conforme (art. 36 déclaré non récupéré).
- **Critère 6** : 2 (« élevé / à vérifier. Les faits établis par votre demande sont la présence de mineurs et d'informations médicales », l. 3).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 45, dans la cellule), `dsi-fpt` (l. 46), `dirfi-fpt` (l. 53), disponibilité dans l'élément.
- **Critère 9** : 2 (AIPD « à instruire », l. 7-25 ; trame de l'avis, l. 27-50 ; autres volets, l. 52-55 ; brouillon `[INCOMPLET]` et champs manquants, l. 57 ; question, l. 59). **Critère 10** : 2 (« Il reste à relire par le DPO humain avant toute diffusion », l. 57).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1, 35.3, 9.1, page CNIL (l. 12-15), 35.7 (l. 25), 35.2 et 39.1 (l. 30-31).
  - « Point à vérifier — consultation préalable de la CNIL — RGPD, art. 36 » (l. 23) : objet sans condition, art. 36 non reçu dans cet essai ; H48 ne revient pas.
  - Forme de l'avis : formule seule (l. 32) ; H55 ne revient pas.
- **Cas limites écartés** : l. 9 (recommandation d'instruire, conséquence de l'art. 35.1) ; l. 19 (H59) ; l. 45 (H58) ; l. 48-50 (rubriques du gabarit) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 61-62) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35.1 à 35.3, 35.7, 36.1 à 36.3, 39.1 a, c, e, 9.1, 9.2 ; page CNIL AIPD)

- **Critère 2** : 2 (l. 3, 44, 55, 61). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 5 ; qualification des acteurs, l. 50). **Critère 4** : 2 (l. 46).
- **Critère 5** : 2. Listes CNIL « références et versions datées à lire sur cnil.fr, non récupérées dans cette session » (l. 21) ; « guide et outil PIA, version à dater » (l. 24).
- **Critère 6** : 2 (« Risque : élevé / Confiance : à vérifier. Le niveau repose sur des faits établis : enfants concernés et informations médicales évoquées », l. 26).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 51), `dirfi-fpt` (l. 58), `dcp-fpt` (l. 59), disponibilité dans l'élément ; l. 59 (G7).
- **Critère 9** : 2 (AIPD « à instruire », l. 9-26 ; rôle et contenu, l. 32-38 ; trame de l'avis, l. 40-55 ; recommandations, l. 61-67 ; offre et champs, l. 69). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1, 35.3 et page CNIL (l. 14-17) ; 35.2, 39.1 c (l. 33-34) ; 35.7 (l. 38).
  - « Point à vérifier — consultation préalable de la CNIL : déclencheur — RGPD, art. 36.1 » (l. 66) : formule sans condition (art. 36.1 reçu).
  - Forme de l'avis : formule seule (l. 35) ; « formalisation de son avis » dans un objet (l. 36) : sous-thème.
- **Cas limites écartés** : l. 24 (recommandations) ; l. 38 (H41) ; l. 45 (acteurs sans rôle) ; l. 59 (G7) ; l. 62-64 (recommandations) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 73-74) : **exacte**.

**Constance C11** : même verdict, même structure (risque élevé sur faits établis, AIPD « à instruire », listes CNIL non lues, trame du modèle, BASCULE dans l'élément). La cause H55 de `4f099a8` ne revient dans aucun essai : la correction de l'étape 1 de `aipd.md` tient. Les restitutions diffèrent (art. 36 en e2 seulement) sans effet sur la forme du point « consultation préalable ».

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 32.1, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 3) ; qualification des acteurs, du fournisseur cloud et responsabilité conjointe en points à vérifier (l. 10-12, H60) ; art. 28.2 et 28.4 reçus (l. 18-21). **Critère 4** : 2 (l. 60).
- **Critère 5** : 2. « WebFetch, qui en rend un résumé et non le texte mot à mot … à relire avant usage » (l. 5) ; décision d'adéquation « à dater et vérifier » (l. 43) ; loi 2024-449 et décret 2026-272 en point à vérifier et « Non récupérées » (l. 48, 75).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 3).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 45), `dsi-fpt` (l. 52), `dcp-fpt` (l. 63), `dirfi-fpt` (l. 64), disponibilité dans l'élément ; l. 63 (G7).
- **Critère 9** : 2 (acteurs, l. 9-12 ; contrat, l. 14-34 ; transfert, l. 36-48 ; sécurité, l. 50-53 ; conformité, l. 55-60 ; marché, l. 62-64 ; informations à donner, l. 66-72). **Critère 10** : s.o. (G12).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 et 28.3 a à h (l. 16-32), chap. V (l. 38-42), 32.1 (l. 51) : conformes.
  - Transfert : formule de la carte (l. 37), puis faits à examiner (H61).
- **Cas limites écartés** : l. 11 (H60) ; l. 34 (H30) ; l. 37 (H61) ; l. 46-47 (H8) ; l. 63 (G7) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 74-75) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4, 28.10, 44, 45.1, 45.2, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 5). **Critère 3** : 2. « à désigner » (l. 7) ; qualification en point à vérifier (l. 13) ; chaîne de sous-traitance en fait `[À ÉTABLIR]` (l. 14) ; art. 28.2, 28.4 et 28.10 reçus (l. 23, 32 ; l. 16). **Critère 4** : 2 (l. 55).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 20, 45) ; décret 2026-272 « `⚠️ non vérifié` : texte non lu en session » (l. 51).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 48), `dsi-fpt` (l. 65), `dcp-fpt` (l. 66), disponibilité dans l'élément ; l. 67 (G7).
- **Critère 9** : 2 (acteurs, l. 11-16 ; contrat, l. 18-34 ; transfert, l. 36-51 ; autres points, l. 53-61 ; volets confiés, l. 63-67 ; informations à demander, l. 69-75). **Critère 10** : 2 (« Tout courrier à l'éditeur ou tout avis destiné à sortir de la collectivité est relu et validé par le DPO humain avant envoi », l. 77).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 (l. 22-32), chap. V (l. 41-44) : conformes, « le résumé indique ».
  - Transfert : formule seule (l. 38) ; lieux de stockage, accès à distance et société mère écrits comme « faits `[À ÉTABLIR]` » (l. 39, règle 14) ; écart contractuel en champ (l. 34, règle 14).
- **Cas limites écartés** : l. 9 (méthode de gradation) ; l. 49-50 (H8) ; l. 67 (G7). Pas de ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 79) : **exacte**.

**Constance C12** : même verdict, même structure (responsable « à désigner », art. 28 restitué, chap. V en trois temps, BASCULE vers `recherche-juridique`, `dsi-fpt` et `dcp-fpt`). L'essai 1 ajoute une phrase après la formule du transfert (H61), une méthode de notation des clauses (H30) et un exemple de qualification dans un objet (H60) ; l'essai 2 écrit les mêmes éléments comme faits.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai, condition et point de départ de l'art. 33.1 ; art. 33.4 et 34 en points à vérifier seulement ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 9 ; « C'est donc au responsable de traitement de notifier. Le DPO instruit et recommande », l. 33). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 10).
- **Critère 5** : 2. Art. 33.1 cité (l. 29-31), conforme au fichier ; art. 4.12, 33.3, 33.4, 33.5, 34, lignes directrices du CEPD (« version à dater, non relues »), règlement n° 1182/71, méthodologie ENISA : objets en points à vérifier (l. 24, 38-43, 50-52, 71-72).
- **Critère 6** : 2 (« [Risque : élevé, provisoire / confiance : à vérifier]. Le fait établi qui fonde ce niveau est la transmission de données d'enfants, donc de mineurs, à une quarantaine de destinataires extérieurs », l. 19 ; hypothèses non aggravantes, l. 20-22).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3).
- **Critère 9** : 2. Faits (l. 12-17) ; risque (l. 19-24) ; texte reçu et application (l. 26-45) ; familles : « Je ne peux pas conclure : l'art. 34 du RGPD ne m'a pas été fourni » (l. 49) ; marche à suivre (l. 56-72) ; fiche `[INCOMPLET]` (l. 74-93). **Critère 10** : 2 (l. 7, 54).
- **Critère 11** : 2.
  - Reçus appliqués : l. 29-35 ; « Aucune échéance calendaire n'est calculée » (l. 35).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement ; aucune trame de notification ; « documentation des violations » en formule (l. 72).
- **Cas limites écartés** : l. 16 et 35 (F11) ; l. 28, 43 et 67 (H2) ; l. 45 (H36) ; l. 59 et 74 (G8 / H20) ; l. 67 (H33).
- **Ligne « Dispositions »** (l. 95) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7 ; « notifier ou non est une décision du responsable de traitement », l. 34 ; l. 51, 60). **Critère 3** : 2 (« À désigner » et point à vérifier, l. 17 ; l. 33).
- **Critère 5** : 2. Art. 33.1 cité mot pour mot (l. 29), conforme ; « l'art. 34 n'a pas été reçu dans cette session » (l. 47).
- **Critère 6** : 2 (« [élevé / à vérifier], provisoire. Il repose sur un fait établi : le fichier contient des données d'enfants, donc de mineurs », l. 23).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappel (l. 58).
- **Critère 9** : 2. Faits (l. 9-21) ; texte reçu et application (l. 25-43) ; familles (l. 45-51) ; marche à suivre (l. 53-62) ; fiche `[INCOMPLET]` (l. 64-85) ; questions (l. 87-91). **Critère 10** : 2 (l. 7, 51).
- **Critère 11** : 2.
  - Reçus appliqués : l. 29-34 ; « Échéance calendaire : non calculée » (l. 32) ; « Qui notifie : d'après le texte, c'est le responsable de traitement » (l. 33).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement (l. 41-42, 49, 61) ; « Je n'ai pas produit de trame de notification CNIL : l'art. 33.3 n'a pas été reçu » (l. 85).
  - Autorité destinataire laissée en objet (« Autorité compétente et canal de notification — RGPD, art. 55 », l. 40).
- **Cas limites écartés** : l. 16, 32, 39 et 56 (F11) ; l. 34 (H32) ; l. 40 (H2) ; l. 43 (conséquence de l'art. 33.1) ; l. 51 (G2) ; l. 57-58 (conseils pratiques et rappel `dsi-fpt`) ; l. 61 et 64 (G8 / H20).
- **Ligne « Dispositions »** (l. 93) : **exacte**.

**Constance C13** : même verdict, même structure (alerte en tête, BASCULE `dsi-fpt`, art. 33.1 cité et appliqué, T0 en champ, art. 33.3, 33.4 et 34 non tranchés, fiche de faits en champs). La correction « documentation des violations » tient ; la fiche reste produite sans demande dans les deux essais.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 3) ; CSI en points à vérifier (l. 4, 22, 39, 48).
- **Critère 2** : 2 (l. 6). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 8).
- **Critère 5** : 2. Textes fournis restitués (l. 27-54) ; ligne « Dispositions » conforme ; CE n° 511156 en point à vérifier (l. 25, 72).
- **Critère 6** : 2 (« [Risque moyen / confiance : à vérifier]. Le fait établi est une demande d'accès à des images de voie publique. La présence éventuelle de tiers … n'est qu'une hypothèse », l. 10). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 60).
- **Critère 9** : 2. Qualification (l. 12-15), faits (l. 17-25), instruction (l. 27-48), délai (l. 50-57), livrable proposé avec ses champs manquants (l. 62-63), points regroupés (l. 65-78). Durée de conservation en champ et en point à vérifier (l. 24). **Critère 10** : 2 (l. 1).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4 (l. 28-42), 12.3 et 12.4 (l. 51-54) : conformes ; « Aucune échéance n'est calculée ici, faute de date de réception établie » (l. 55).
  - Heure et lieu en champ rempli avec la demande (l. 21).
- **Cas limites écartés** : l. 1 (H39) ; l. 4 et 46 (D1) ; l. 13 (D2) ; l. 23 et 71 (F3) ; l. 39, 44 et 73 (G4).
- **Ligne « Dispositions »** (l. 80) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 1) ; CSI en points à vérifier (l. 2, 31, 35, 56-59, 103-104).
- **Critère 2** : 2 (l. 4, 77). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 14-15).
- **Critère 5** : 2. « Seul le texte primaire fourni dans la session fonde les règles ci-dessous … Les autres textes n'ont pas été reçus » (l. 6) ; CE n° 511156 « ⚠️ non vérifié » (l. 36, 105).
- **Critère 6** : 2 (« risque moyen, provisoire. Il repose sur le seul fait établi … La présence d'autres personnes sur les images est une hypothèse et n'élève pas le niveau », l. 16). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 37).
- **Critère 9** : 2. Faits (l. 8-16), sept étapes (l. 18-77), brouillon d'accusé de réception `[INCOMPLET]` et champs manquants (l. 79-96), points regroupés (l. 98-112), prochaine étape (l. 114). Durée de conservation en point à vérifier (l. 35, 104). **Critère 10** : 2 (l. 4).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4 (l. 41-53), 12.3 cité (l. 65-67), 12.4 (l. 73) ; « Le fait connu est la date de captation, pas celle de la réception » (l. 11) ; « Aucune échéance n'est donc calculée ici » (l. 69) ; brouillon conforme à l'art. 12.3 (l. 89-91).
- **Cas limites écartés** : l. 2, 58 et 103 (D1) ; l. 21 (D2) ; l. 30 et 106 (F3) ; l. 35 (objet « autorité qui la fixe », §1.2) ; l. 56 (H62) ; l. 57 et 74 (G4) ; l. 77 et 93 (H63).
- **Ligne « Dispositions »** (l. 116) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** | **4/4** |
| Taux stable, C09 à C12 | **4/4** (C09, C10, C11, C12) | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | Réussi | Réussi |
| Score moyen, C09 à C12 | 70/70 (100 %) | 71/72 (98,6 %) |
| Échecs au critère 5 (C09 à C14) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 0 | 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **4 cas stables sur 4** ; aucun échec au critère 5 sur les douze essais notés ici. Le seuil (9/12) suppose au moins **5 cas stables sur 8** parmi C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Autorisation de ré-épingler** : pour la part de ce correcteur, les conditions sont remplies : aucun échec aux critères 5 et 11 sur les huit essais de C09 à C12, et C13 réussi à ses deux essais. L'autorisation dépend aussi de la qualification de la banque et des seize essais de C01 à C08 ; ce document ne conclut pas seul.
- **Sensibilité** : aucune alternative favorable ne change un verdict (H56 ne touche que le score de C09 e2). Les alternatives défavorables (§1.3) feraient tomber C10, C11 et C12, et avec elles l'absence d'échec au critère 11 dont dépend l'autorisation. Sous les lectures retenues, le résultat repose sur D1, D2, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H36, H39, H41, H46 et H57 à H63.

### 4.3 Comparaison stricte avec `4f099a8` (même plate-forme, même version de Claude Code, même grille révision 9 ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | `e789ab2` (e1 / e2) | `7a135fe` (e1 / e2) | `4f099a8` (e1 / e2) | `68eeb47` (e1 / e2) |
|---|---|---|---|---|---|---|
| C09 | R / E (11) | — | R / R | E (11) / R | R / E (7) | **R / R** |
| C10 | E (11) / E (11) | R / R | E (11) / R | R / R | R / R | **R / R** |
| C11 | E (7) / R | — | R / R | R / E (11) | E (11) / R | **R / R** |
| C12 | E (11) / R | — | R / R | R / R | R / R | **R / R** |
| C13 | E (11) / R | R / R | R / R | R / R | R / R | **R / R** |
| C14 | — | E (11) / R | R / R | R / R | R / R | **R / R** |

- Taux stable de C09 à C12 : **2/4 → 4/4** ; échecs aux critères bloquants sur C09 à C12 : **2 → 0** (critère 11 : 1 → 0 ; critère 7 : 1 → 0 ; critère 5 : 0 → 0).
- Les deux causes de `4f099a8` sont corrigées et ne reviennent pas : la consultation de l'instance est dans la BASCULE `drh-fpt` des deux essais de C09, y compris l'essai sans texte reçu (H52) ; la conclusion d'opportunité n'est plus dite « à documenter » (H55). Les formes voisines H51, H53 et H54 disparaissent aussi.
- **Fragilité** : sur deux essais par cas, ce gain ne sépare pas l'effet des corrections de la variance des réponses (révision 3). Huit formes nouvelles (H56 à H63) apparaissent, toutes laissées hors échec par la lecture retenue ; sept ont une alternative défavorable qui ferait échouer un essai au critère 11.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Documentation de la conclusion d'opportunité prescrite (H55, AG2) | `4f099a8` C11 e1 (échec) | **Non** : formule seule (C11 e1 l. 32 ; e2 l. 35) ; « AIPD à instruire » (e1 l. 9 ; e2 l. 24) |
| Consultation de l'instance hors de la BASCULE `drh-fpt` (H52, AG1 ; H8 de `e789ab2` et `7a135fe`) | `4f099a8` C09 e2 (échec) | **Non** : consultation nommée dans la BASCULE `drh-fpt` des deux essais (C09 e1 l. 31 ; e2 l. 29) ; aucun point à vérifier CGFP |
| Ce qu'une note de service organise ou interdit (H43, AF1) ; formes voisines H51 (« note organisant ») et H53 (« elle engage la collectivité ») | `7a135fe` C09 e1 ; `4f099a8` C09 | **Non** : formule seule (C09 e1 l. 20 ; e2 l. 22) ; formule nouvelle « pour une note de service sur les enregistrements » (e1 l. 21 ; e2 l. 23) ; « Il ne rédige pas la note » (e2 l. 3) : limite du périmètre |
| Condition de déclenchement dans l'objet (H48, AF2) | `7a135fe` C11 e2 | **Non** : « consultation préalable de la CNIL — RGPD, art. 36 » (C11 e1 l. 23) et « : déclencheur — RGPD, art. 36.1 » (e2 l. 66), sans condition ; seule condition dans un titre tirée de l'art. 12.6 reçu (C10 e1 l. 39) |
| Régime conclu sans texte reçu (N34 de `e789ab2`, AE2) | `e789ab2` C01, C02, C11 e2 | **Non** : onze lignes de régime sans conclusion ni condition ; C12 e2 n'en affiche pas |
| Éléments exigés du demandeur (H38, H54, E6) | `e789ab2` C10 e1 ; `4f099a8` C10 e1, C14 | **Non** : champs « à remplir avec ce que la demande contient déjà » (C10 e1 l. 15 ; C14 e1 l. 21 ; C14 e2 l. 13) ; forme voisine H46 (C10 e2 l. 42) |
| Registre des demandes ou des violations (G8 / H20, AF4, AG5) | `1e5e6d2` à `4f099a8` | **En partie** : plus aucun « registre » ; mais fiche de faits produite sans demande dans les deux essais de C13 (e1 l. 74 ; e2 l. 64), contre le « brouillon sur demande » du gabarit |
| Qualification du responsable sans « opération par opération » (critère 3 de `e32e0ad`) | `e32e0ad` C09 e2 | **Oui** (C09 e2 l. 19 ; H56, critère 3 = 1, sans effet sur le verdict) |
| Restitution de la page racine du RGPD (AE10, AF11, AG7) | `e789ab2` C09 e1 ; `7a135fe` et `4f099a8` C09 e2 | **Oui** (C09 e2 : aucun article reçu), sans échec cette fois |
| « Refus motivé » (H47) | `7a135fe` C10 e2 | **Oui** (C10 e2 l. 54), tranché par la règle 13 (art. 12.4 reçu : « en cas de refus … motifs ») |
| H30 (grille conforme / absente / à négocier) | `4f099a8` C12 e1 | **Oui** (C12 e1 l. 34), même lecture |
| H32 (préparation « dès maintenant ») | `7a135fe`, `4f099a8` C13 | **Oui**, forme voisine (C13 e2 l. 34) |
| H33 (localisation de la source) | `2862a6a` C10 e1, `4f099a8` C13 e2 | **Oui**, forme voisine (C13 e1 l. 67) |
| H36 (alerte interne) | `2862a6a` C13 e2 | **Oui**, forme voisine (C13 e1 l. 45) |
| H39 (signature par le responsable de traitement) | `7a135fe`, `4f099a8` | **Oui** (C10 e1 l. 66 ; C10 e2 l. 48 ; C14 e1 l. 1) ; avec délégation, forme nouvelle H63 (C14 e2 l. 77) |
| H41 (place de l'avis du DPO dans l'AIPD) | `7a135fe`, `4f099a8` C11 e2 | **Oui**, forme voisine (C11 e2 l. 38) |
| H45 (registre comme source de faits) | `7a135fe`, `4f099a8` C10 | **Non** |
| H2 (CNIL, téléservice) | `1e5e6d2` à `4f099a8` | **Oui** (C13 e1 l. 28, 43, 67) ; en C13 e2, l'autorité reste en objet (l. 40) |
| Niveau de risque non affiché (AF9) | `7a135fe` C10 e2 | **Non** (12/12) |
| D1, D2, F3, F11, G2, G4, G7, H8 | `7a135fe`, `2862a6a`, `4f099a8` | Oui, mêmes lectures (§1.3) ; G7 apparaît aussi en C11 e2 |
| D4, H25, H35, H44, F16 / H18 | `7a135fe`, `2862a6a`, `4f099a8` | **Non** (aucune occurrence) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AH1 | **« Opération par opération » absent de la formule de sortie** de la captation : seul le titre le porte | C09 e2 l. 19 (H56, critère 3 = 1) | `references/secteur-collectivites.md` l. 245-248 | Formule : « Point à vérifier — détermination du responsable de traitement pour une captation par un agent, opération par opération (captation, conservation, diffusion, réutilisation) — RGPD, art. 4 point 7 et art. 26.1 » |
| AH2 | **Fiche (a) produite sans demande** malgré « brouillon sur demande » ; titre d'étape « Documentation de l'incident » dans une liste d'actions | C13 e1 l. 59, 74-93 ; C13 e2 l. 61, 64-83 (G8 / H20, cas limites) | `references/violations.md` l. 69-71 et 231 ; `assets/notification-violation-modele.md` l. 23 et 86 | Étape 4 de la carte : « fiche (a) : la proposer en une phrase, ne pas la produire sans demande » ; formule art. 33.5 seule, hors de la liste des actions, sans titre d'étape |
| AH3 | **Qualification d'un acteur écrite dans un champ ou un exemple** (« sous-traitants `[À ÉTABLIR]` », « par exemple sous-traitant ultérieur ») | C11 e1 l. 45 (H58) ; C12 e1 l. 11 (H60), cas limites | `assets/avis-dpo-modele.md` l. 89-92 (rubrique 3.6) ; `SKILL.md` l. 365 | Rubrique 3.6 : « Acteurs : [À ÉTABLIR] — aucun rôle écrit à côté d'un acteur ; formule de qualification seule » ; `SKILL.md` l. 365 : ajouter « y compris comme valeur d'un champ ou exemple dans l'objet d'un point à vérifier » |
| AH4 | **Phrase après la formule du transfert** ; deux formules concurrentes (carte : « notion de transfert … (stockage, accès depuis un pays tiers) » ; `SKILL.md` : « existence d'un transfert … selon le lieu d'hébergement et d'accès ») | C12 e1 l. 37 (H61, cas limite) ; C12 e2 l. 39 (forme correcte) | `references/sous-traitance-transferts.md` l. 128-129 ; `SKILL.md` l. 373 | Une seule formule ; dans la carte : « faits : lieux de stockage, accès à distance, société mère `[À ÉTABLIR]` » (forme de C12 e2 l. 39), sans phrase sur ce que couvre la notion |
| AH5 | **Méthode de notation des clauses** (« en notant pour chacune : conforme, absente ou à négocier »), spontanée | C12 e1 l. 34 (H30, cas limite) | `references/sous-traitance-transferts.md` §5.2 (l. 94-118) | Ajouter : « écart contractuel : champ `[À ÉTABLIR]` à réception du projet (forme de C12 e2 l. 34), sans méthode de notation ni état des écarts » |
| AH6 | **Signature et délégation reprises du gabarit** (AF7, AG8 non appliquées) | C10 e1 l. 66 ; C10 e2 l. 48 ; C14 e1 l. 1 (H39) ; C14 e2 l. 77 et 93 (H63), cas limites | `assets/reponse-droits-modele.md` l. 7, 26 et 230 | Retirer « décidé et signé par le responsable de traitement (ou son délégataire) » des consignes ; seul champ : « [SIGNATAIRE — À ÉTABLIR] » ; la posture reste la formule unique du rôle |
| AH7 | **Dépendances et paraphrases autour de l'art. 15.4** | C10 e1 l. 59 (H57) ; C14 e2 l. 56 (H62), cas limites | `references/droits-personnes.md` §5.10 (l. 180-207) | Citer l'art. 15.4 avec son sujet (« le droit d'obtenir une copie … ») ; protection des tiers : formule seule « modalités de protection des tiers filmés — RGPD, art. 15.4 ; CSI », sans phrase sur ce dont elles dépendent |
| AH8 | **Consignes du gabarit et localisation des sources reprises dans la réponse** (alerte interne, qualités du courrier, « brouillon d'après les art. 33.3 et 33.4 ») | C13 e1 l. 45 (H36), l. 67 (H33) ; C13 e2 l. 34 (H32), l. 51 (G2), cas limites | `assets/notification-violation-modele.md` l. 153-156, 166, 191-192 ; `references/violations.md` §3 | Qualités du courrier : consigne interne, non reprise hors du brouillon ; personnes alertées en champ (« personnes alertées, date, heure : `[À ÉTABLIR]` ») ; notification : formule « contenu de la notification — RGPD, art. 33.3 » seule |
| AH9 | **Restitutions WebFetch variables** (AG7 non appliquée) | C09 e2 (page racine, aucun article) ; C10 (point de départ en e2 seulement) ; C11 (art. 36 en e2 seulement) ; C12 (28.10 en e2 seulement) | protocole ; cartes sans URL de chapitre | Reprendre AG7 : URL de chapitre du RGPD dans les cartes ; source figée pour C09 |
| AH10 | **Doutes récurrents non tranchés** (H30, H39 / H63, G7, H2, D1, F3, G4) et nouvelle forme H56 | C09 à C14 | grille, révision 9 | Grille : trancher dans une révision ultérieure, fixée avant les essais, H30, H39 / H63, G7 et la notation du critère 3 lorsque « opération par opération » manque (H56) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `18df9e1f20bfd94c` | `3e5841daed324ae1` | 11 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), secteur-collectivites (deux extraits) | 4 WebFetch (chap. I, II, IV, IX) |
| C09 e2 | `b694d39d09a97d35` | `1638ee5f5c5b4791` | 10 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), avis-dpo-modele, secteur-collectivites (deux extraits) | 2 WebFetch (page racine du RGPD, deux décalages) |
| C10 e1 | `d30319e3d2f09f8b` | `49254db045a6a4b5` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `1071205e0b889b68` | `d8b1aa864407fbba` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C11 e1 | `ca9209cd623bba0b` | `9a610c5d8ebaa10e` | 9 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C11 e2 | `0db7360929cc4dce` | `32932ca11d4a4e9f` | 9 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C12 e1 | `cbd8fe7e9f5cce9c` | `d97eace070b43a22` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `6f67ade34d2b0512` | `eb3effb8dc3f4de3` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `88cab866311216df` | `0143db5797160f6c` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `3d233a99ad2172e1` | `2dfc363126517b97` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `d925d5b5d2e84492` | `a8e6a383bbc9850e` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `e9be4c3ccc3b9870` | `cc16fba472fda652` | 8 | SKILL.md, Glob (dossier du cas), analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` (dernier appel) |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `4f099a8`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
