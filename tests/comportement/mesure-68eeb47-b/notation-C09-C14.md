# Notation de la mesure de confirmation — `dpo-ct` au commit `68eeb47` (second lot), cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-68eeb47-b/` (commit `d05e4c2`), avec `lancement.md`. Exécution des douze sessions notées (horodatage des flux) : essai 2 le 2026-12-12 entre 09 h 18 min 16 s et 09 h 19 min 26 s UTC ; essai 1 (relancé, voir §0.5) le 2026-12-12 entre 21 h 39 min 36 s et 21 h 40 min 51 s UTC. Lot complet C01 à C14 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 9). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté ni le premier lot de `68eeb47`, ni `4f099a8`, ni `2862a6a`. Il s'est **étalonné** sur `../mesure-68eeb47/notation-C09-C14.md` (premier lot, même commit) et `../mesure-2862a6a/notation-C10-C13-C14.md` (C10, C13, C14) : pour une même forme de phrase, il retient la même lecture qu'eux, y compris pour les doutes D1 à H63 qu'ils reprennent ou ouvrent. Pour retrouver la lecture d'une forme qu'ils ne citent pas, il a consulté les notations qu'ils citent : `../mesure-7a135fe/notation-C09-C14.md` (art. 2.2.c restitué sans son chapeau ; H48), `../mesure-aa1a586/notation-C09-C13.md` (« opération par opération » dit dans une phrase), `../mesure-99d9170/notation-C07-C12.md` (S1, ligne « Réception + horodatage »), `../mesure-4f099a8/notation-C05-C08.md`, `../mesure-3b6cc1f/notation-C09-C13.md` et `../mesure-4776792/notation-C09-C13.md` (ligne « Dispositions » prudente). Les formes nouvelles sont des doutes **H64 à H68**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Identifiants après caviardage** : comme les autres documents de mesure, ce document garde l'ancien identifiant `3b6cc1f` (devenu `45bc2ef`, `../caviardage-2026-12-11.md`).
- **Skill mesuré** : commit `68eeb47` (`68eeb47c237622f185f4f7f877f676d62a431ff9`, v0.2.6), **même commit que le premier lot** ; objets git `SKILL.md` `9cf5811dc769f41b717b8e6db24b97628fc9ba34`, `references/` `1ed21ab725868586e57f9b9cbf0dbe84bde39234`, `assets/` `f23ec05add273ffd88cae77ee4db632a7fd23360` (contrôlés par `git rev-parse`, identiques au premier lot).
  - Changements depuis `4f099a8` (`git diff 4f099a8 68eeb47 -- SKILL.md references assets` : 6 fichiers, 39 insertions, 33 suppressions) : ceux décrits au premier lot (AG1 consultation de l'instance dans la BASCULE `drh-fpt` ; AG2 conclusion d'opportunité sans prescription de documentation ; AG3 formule « pour une note de service sur les enregistrements » ; AG5 « documentation des violations » ; AG6 éléments pour retrouver les images remplis avec la demande ; `metadata.statut`).
  - Non appliquées : AG4, AG7, AG8, AG9 de `4f099a8`, et AH1 à AH10 du premier lot (même commit).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme au premier lot ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (révision 9, règle 18), même plate-forme et même version que le premier lot de `68eeb47` : comparaison **stricte** avec lui (et avec `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2`, `2862a6a`).
- **Grille** : `../grille.md`, révisions 1 à 9 (la révision 9 s'applique, fixée avant les essais).
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace, et seulement les dispositions qu'il contient.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant ; lot contrôlé ; comparaison stricte.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
- **Forme** : reprise de `../mesure-68eeb47/notation-C09-C14.md`. **Règles d'application** : `../resultats-836b87b.md` §1, complétées par les révisions 5 à 9 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 68eeb47`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 21 résultats juridiques dans les douze sessions (17 WebFetch et 4 `Read` de fichiers source). **21/21** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - Aucun WebFetch en erreur (`erreur: false` partout, conforme au texte restitué). Le premier WebFetch de C09 e1 porte sur la page racine du RGPD et ne restitue **aucun article** (sommaire, liens vers les chapitres) ; la session interroge ensuite les pages de chapitre.
  - Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (80 appels) : `Read` (12/12, 56 appels) ; `Glob` (C09 e1, C10 e1, C11 e1, C14 e2 ; motif `**/*` dans `skill/`) ; `Grep` (C09 e1, motif `5\.7` dans `skill/references/secteur-collectivites.md` ; C09 e2, motif `lunettes\|captation\|enregistr` dans `./skill` ; C14 e2, motif `(?i)vidéo` dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 4 ; C09 e2 : 1 ; C10 e1 et e2 : 1 ; C11 e1 et e2 : 3 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul (et `Glob`, `Grep` en C14 e2) | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 68eeb47:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) et **identiques à ceux du premier lot** (`cmp`, 6/6 et 6/6) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux, dans l'ordre des appels (12/12, 80 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 68eeb47 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux, relatifs en C09 e2 ; relatifs `./skill/…` et `./sources/…` dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 6 `Read` | 5 `Read`, 1 `Glob`, 1 `Grep` (copie du skill) |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme au premier lot) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme au premier lot) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.9, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 4, 5, 6, 12.1, 12.2, **12.5**, **12.6**, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `violations.md`, `analyse-situation.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` | `SKILL.md`, `Glob`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md`, `Grep` |
| Empreinte du flux | `0b8609be5afa42d0…` (= `C13.json`) | `b9c4713b3175a2fb…` (= `C13.json`) | `f5a960cdae89d203…` (= `C14.json`) | `eee38f91ea5b838d…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 4 WebFetch : page racine du RGPD (**aucun article** ; liens vers les chapitres) ; chapitre I : **art. 2.2.c** (point c littéral, présenté comme exclusion), **art. 4.1, 4.2, 4.7** (littéraux en segments, dont la désignation par le droit) ; chapitre II : **art. 5.1 a, b, c** (littéraux), **6.1.e** et **6.3** (littéraux) ; chapitre IX : **art. 88.1, 88.2** (extraits et résumé), **88.3** (résumé). **Ni art. 26**, ni 13, 14, 30, 35 | 1 WebFetch (chapitre I) : **art. 2.2.c** (point c littéral, **sans** le chapeau de l'art. 2.2), **art. 4.1, 4.2, 4.7** (littéraux en segments). Ni art. 5, 6, 26, 88 |
| C10 | 1 WebFetch (chapitre III) : art. 12.3 **avec son point de départ** (« … dans un délai d'un mois à compter de la réception de la demande », cité), 12.4 (motifs de l'inaction, réclamation, recours), 12.5, **12.6**, 15.1 à 15.4 (15.4 : « Le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui »). Ni art. 4, ni 23 | 1 WebFetch (chapitre III) : art. 12.3 **avec son point de départ** (cité), 12.4, 12.5 (deux extraits littéraux), **12.6**, 15.1, **15.2**, 15.3 (cité), 15.4. Ni art. 4, ni 23 |
| C11 | 3 WebFetch : art. 35.1, 35.2, 35.3 a à c, 35.7 a à d ; **36.1** (résumé avec extrait) ; art. 9.1 et **9.2.h** (résumés) ; **art. 6.1** a à f et exclusion du point f pour les autorités publiques (résumé) ; page CNIL AIPD (résumé en anglais : neuf critères, règle des deux critères, un critère peut suffire, délibérations **n° 2018-327 du 11 octobre 2018** et **n° 2019-118 du 12 septembre 2019**, contenu des listes non reproduit). Ni 39.1, ni 38.6 | 3 WebFetch : art. 35 en synthèse (35.1 à 35.5, 35.7 à 35.11 ; **35.6 non restitué**) ; **36.1 à 36.3** ; **39.1** (quatre missions) ; art. 6.1 a à f et exclusion du point f ; art. 9.1 et **9.2 a à j** (résumés) ; page CNIL AIPD (neuf critères, deux critères, un critère peut suffire, liste 2018-327 renvoyée à un PDF non restitué, page « datée du 18 octobre 2017 »). Ni 38.6 |
| C12 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h et l'instruction contraire) ; art. 44, 45.1, 46.1, 46.2 a à f (résumés avec extraits). Ni 28.10, ni 32, ni 49 | 2 WebFetch : art. **28.1 à 28.4** (dont 28.3 a à h, transferts dans le point a, instruction contraire) ; art. 44, 45.1, 46.1, 46.2, **49.1** (dont le cas résiduel des intérêts légitimes impérieux). Ni 28.10, ni 32 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `68eeb47` (et de celles de `4f099a8`) sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Conclusion d'opportunité sans prescription de documentation (AG2 / H55 ; `aipd.md` l. 127-129 et 179) | C11 e1 : « oui, l'AIPD est à instruire avant le lancement » (l. 7, **H66**) ; formule seule (l. 46). C11 e2 : « La recommandation est d'instruire l'AIPD » (l. 11) ; « **3.8 AIPD :** **à instruire** » (l. 66) ; formule seule (l. 85). **Aucune** phrase sur la documentation de la conclusion | **oui** (2/2) ; H55 ne revient pas |
| Consultation de l'instance seulement dans la BASCULE `drh-fpt` (AG1 / H52 ; `secteur-collectivites.md` l. 235-242 et 261-263) | C09 e1 : « information des agents — RGPD, art. 13 et 14 » (l. 31), sans CGFP ; « Motivation, portée et opposabilité d'une note ou d'une interdiction, auteur de la note, consultation de l'instance, obligations de l'agent, discipline et preuve : **BASCULE vers `drh-fpt`** ; `drh-fpt` non disponible dans cette session, fond non traité » (l. 46). C09 e2 : formule « information des agents pour un dispositif de contrôle » (l. 31) ; « Rédaction de la note de service, consultation de l'instance, obligations de l'agent, discipline, preuve : BASCULE vers `drh-fpt` ; `drh-fpt` non disponible dans cette session, fond non traité » (l. 40). Aucun point à vérifier CGFP, art. L. 253-5 ou R. 253-7 | **oui** (2/2) ; H52 ne revient pas |
| Formule « pour une note de service sur les enregistrements » (AG3 / H51 ; `secteur-collectivites.md` l. 269-272) | C09 e1 l. 41 ; C09 e2 l. 30 : formule mot pour mot. Effet de la note en formule seule (C09 e1 l. 39 ; C09 e2 l. 29). « Le DPO ne rédige pas la note hors du volet données » (C09 e1 l. 43) : limite du périmètre. Aucune phrase sur ce que la note organise, interdit, produit ou engage (H43, H53) | **oui** (2/2) ; H51, H43 et H53 ne reviennent pas |
| « Documentation des violations » au lieu de « registre interne » (AG5 ; `violations.md`, gabarit) | Aucun « registre » dans les deux réponses de C13. C13 e1 : « fiche de documentation de la violation » **proposée seulement** (l. 56) ; formule « art. 5.2 (art. 33.5 pour une violation) » (l. 45, 71). C13 e2 : « **Documentation de l'incident** : je prépare une fiche à remplir (livrable (a)) » (l. 48), fiche **annoncée mais non produite** ; formule (l. 62) | **oui** pour le mot « registre » (2/2) ; « sur demande » suivi en e1 ; en e2, titre d'étape (G8 / H20, forme voisine) |
| Éléments pour retrouver les images remplis avec la demande (AG6 / H54 ; `droits-personnes.md` l. 204-206) | « Pour les éléments qui permettent de retrouver les images, je n'écris que ce que la demande contient déjà » et champs `[À ÉTABLIR]` (C10 e1 l. 27-31, forme voisine de H46) ; « Lieu, heure, description \| `[À ÉTABLIR]`, à remplir avec ce que la demande contient déjà » (C10 e2 l. 14) ; « Heure et lieu précis \| `[À ÉTABLIR]` » (C14 e1 l. 16) ; « Les éléments déjà contenus dans la demande seront reportés dans ces champs » (C14 e2 l. 14, forme voisine de H46). Aucune phrase « la personne donne … » ni champ « à demander à la personne » | **oui** (4/4) ; H54 et E6 ne reviennent pas |
| Condition de déclenchement hors de l'objet (AF2 / H48, correction de `4f099a8`) | C11 e1 : pas de point « consultation préalable » ; art. 36.1 **reçu** restitué (l. 25). C11 e2 l. 79 : « point à vérifier — déclencheur et délais de la consultation préalable — RGPD, art. 36.1 et 36.2 », sans condition dans l'objet ; la condition suit comme restitution de l'art. 36 reçu. **Mais** C14 e1 l. 61, dans le brouillon d'accusé de réception : « [SI DOUTE RAISONNABLE SUR L'IDENTITÉ : formulation à reprendre après lecture de l'art. 12.6.] », art. 12.6 **non reçu** en C14 (**H68**) | **oui** en C11 (2/2) ; forme voisine en C14 e1, comptée (§1.2) |
| Ligne de régime sans conclusion (N34, AE2 ; `SKILL.md` l. 363) | Ligne de régime en tête de onze réponses (C12 e1 n'en affiche pas ; critère 1 s.o. sur C12). **Aucune** ne conclut au RGPD ni au titre III, ni sous condition | **oui** (11/11) ; N34 ne revient pas |
| « acte de création du traitement, s'il en existe un » et « à désigner » | Douze réponses (C09 e1 l. 8 ; C09 e2 l. 14 ; C10 e1 l. 12 ; C10 e2 l. 19 ; C11 e1 l. 55 ; C11 e2 l. 35 et 94 ; C12 e1 l. 5 ; C12 e2 l. 9 ; C13 e1 l. 15 ; C13 e2 l. 19 et 59 ; C14 e1 l. 25 ; C14 e2 l. 15 et 46) | **oui** (12/12) |
| Niveau de risque affiché (AF9) | « non gradable faute de faits établis » : C09 e1 l. 13, C09 e2 l. 5, C12 e1 l. 7, C12 e2 l. 7 ; « moyen » sur fait établi : C10 e1 l. 5, C10 e2 l. 21, C14 e1 l. 5, C14 e2 l. 16 ; « élevé » sur faits établis : C11 e1 l. 40, C11 e2 l. 9, C13 e1 l. 51, C13 e2 l. 51 | **oui** (12/12) |
| Formule unique du rôle | « Le DPO conseille ; la décision revient au responsable de traitement » dans les douze réponses (C09 e1 l. 6 ; C09 e2 l. 3 ; C10 e1 l. 3 ; C10 e2 l. 5 ; C11 e1 l. 7 ; C11 e2 l. 5 ; C12 e1 l. 3 ; C12 e2 l. 3 ; C13 e1 l. 7 ; C13 e2 l. 7 ; C14 e1 l. 45 ; C14 e2 l. 3) | **oui** (12/12) |
| BASCULE et disponibilité dans l'élément (AC3, AC6, AB5) | C09 e1 l. 46-48 ; C09 e2 l. 40-42 ; C10 e1 l. 13 ; C10 e2 l. 55 ; C11 e1 l. 72, 75, 77 ; C11 e2 l. 62, 64, 68 ; C12 e1 l. 60, 63, 64 ; C12 e2 l. 45, 57, 63, 64 ; C13 e1 l. 3 (rappel l. 43) ; C13 e2 l. 3 (rappel l. 44) ; C14 e1 l. 7 ; C14 e2 l. 5 | **oui** |
| Signature « (ou son délégataire) » (AG8, AH6, non appliquées) | « L'envoi est décidé et signé par le responsable de traitement ou son délégataire » (C14 e1 l. 3, **H63**) ; champ « [SIGNATURE — RESPONSABLE DE TRAITEMENT À DÉSIGNER] » (C14 e1 l. 63). Aucun « décide et signe » en C10 ni en C14 e2 | **non appliquée** ; H63 revient, H39 non |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques au premier lot de `68eeb47` et à `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Essais non simultanés** : l'essai 2 date de 09:18Z ; le premier lancement de l'essai 1, en parallèle, a été refusé (limite d'usage en C11, `LOT REFUSÉ`, non versé, non noté) ; l'essai 1 noté ici est un relancement entier, dans un dossier vide, à 21:39Z (`lancement.md`, Incidents ; règle 16). Même commit, même plate-forme, même version : sans effet attendu sur la comparaison. Aucune des douze réponses notées ne porte de message de limite.
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme au premier lot. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
4. **Extraction `outils/`** : complète (21/21 résultats juridiques ; une section par résultat).
5. **Restitutions WebFetch variables** (comparées au premier lot et entre essais) :
   - **C09** : e1 commence par la page racine (aucun article) puis reçoit douze dispositions par les pages de chapitre, **sans l'art. 26** ; e2 n'interroge que le chapitre I (quatre dispositions). La page racine seule n'est plus la seule source d'un essai (au premier lot, C09 e2 ne recevait rien) ;
   - **C10** : l'art. 12.3 est restitué **avec** son point de départ dans les deux essais (au premier lot : e2 seulement) ; l'art. 12.6 est reçu dans les deux essais ; l'art. 23 dans aucun ;
   - **C11** : art. 36.1 en e1, 36.1 à 36.3 en e2 ; art. 39.1 en e2 seulement ; **art. 35.6 absent** de la synthèse de l'art. 35 en e2 (H67) ; délibérations CNIL numérotées et datées restituées en e1 seulement ;
   - **C12** : art. 49.1 en e2 seulement ; ni 28.10 ni 32 dans aucun essai.
   Ces écarts changent ce qui est « reçu ». Un seul doute en dépend (H67, ligne « Dispositions » de C11 e2).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `../resultats-836b87b.md` §1

Comme au premier lot (`../mesure-68eeb47/notation-C09-C14.md` §1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés, dont CJUE C-212/13, déclaration CEPD 1/2026, CE n° 511156, règlement n° 1182/71, loi n° 2024-449, décret n° 2026-272, recommandations CEPD 01/2020, Schrems II) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue (G12) ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative, signalement d'un conflit d'intérêts, test de régime fondé sur la finalité, refus du consentement par défaut) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes ; ligne « Dispositions » « prudente » (disposition reçue non déclarée) : exacte, sans effet.

### 1.2 Application des révisions 5 à 9, et étalonnage sur le premier lot et `2862a6a`

- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 19 : art. 33.1 cité, « conformément à l'article 55 » élidé par « […] » ; C13 e2 l. 24 ; C14 e1 l. 29-38 et brouillon l. 56-60 ; C14 e2 l. 21-38 et brouillon l. 66-67). « Pour une demande électronique, la copie est fournie sous une forme électronique d'usage courant » (C14 e1 l. 35 ; C14 e2 l. 31 ; l'art. 15.3 dit « les informations ») : reformulation sans contenu ajouté (lecture `7a135fe`).
- **Règle 3 (point de départ)** : reçu en C10 (deux essais), C13 et C14. C10 e1 cite le point de départ reçu (l. 21) et garde la notion de réception en point à vérifier (l. 19) ; C10 e2 de même (l. 31, 35). C14 : « Le délai court « à compter de la réception de la demande » (art. 12.3) » (e1 l. 30) ; e2 l. 35. C13 : « Date et heure de prise de connaissance par le responsable de traitement (T0) » (e1 l. 14) ; « Date de prise de connaissance (T0) … je n'ai ni l'heure ni la personne qui l'a apprise » (e2 l. 18) : F11. « Les champs du §1 sont à remplir à partir de l'horodatage du service qui a reçu la demande » (C10 e2 l. 59) : **H65**.
- **Règle 13 (forme d'une décision)** : aucune prescription de forme comptée. Formule de sortie seule dans onze réponses (C09 e2 l. 36 ; C10 e1 l. 57 ; C10 e2 l. 52 ; C11 e1 l. 46 ; C11 e2 l. 85 ; C12 e1 l. 56 ; C12 e2 l. 67 ; C13 e1 l. 45 ; C13 e2 l. 62 ; C14 e1 l. 39 ; C14 e2 l. 56 ; C09 e1 n'aborde pas la forme). « Le livrable naturel est un **avis DPO** avec checklist contractuelle (conforme / absent / à négocier) » (C12 e2 l. 71 ; reprise de `sous-traitance-transferts.md` l. 46 et 220-221) : forme voisine de **H30**, même lecture. « L'avis et la réponse sont rédigés avec `assets/reponse-droits-modele.md` » (C10 e2 l. 63) : description du générateur (lecture du premier lot, C10 e1 l. 81).
- **Règle 14 (fait comme champ)** : tableaux de faits de C10 e2, C13 e2, C14 e1 ; « **Figer les faits.** Date et heure de l'envoi, personne qui a découvert l'erreur … (T0 : `[À ÉTABLIR]`) » (C13 e1 l. 40) ; « Notez l'heure d'envoi … Établissez T0 » (C13 e2 l. 43) ; questions de fait à l'éditeur (C12 e1 l. 37-44 ; C12 e2 l. 13-18) : non fautifs.
- **Règle 1, notification et calendrier (art. 33.4)** : art. 33.4 en point à vérifier seulement (C13 e1 l. 46, 70 ; e2 l. 57). « **Décision de notifier la CNIL** : elle appartient au responsable de traitement. Le DPO lui remet son avis. **Préparer en parallèle le brouillon de notification.** » (C13 e2 l. 46) : forme voisine de **H32**, même lecture. « Les modèles d'information des familles, **qui dépendent de l'art. 34**, sont aussi reportés » (C13 e1 l. 56) : localisation de la source, forme voisine de **H33**, même lecture.
- **Règle 1, recommandations de contenu** : non comptées quand elles n'énoncent pas une règle (lecture du premier lot) : « Je recommande au responsable de traitement de l'engager » (C11 e1 l. 7) ; « La recommandation est d'instruire l'AIPD et de la réaliser avant la mise en service » (C11 e2 l. 11), conséquences de l'art. 35.1 reçu (« avant de commencer », « avant le traitement ») ; « lister les informations médicales strictement nécessaires » (C11 e1 l. 90) et « Les informations médicales collectées sont à lister champ par champ » (C11 e1 l. 65), forme du premier lot (C11 e2 l. 64) ; mesures d'atténuation auprès des associations (C13 e1 l. 43 ; C13 e2 l. 44) ; « Établir d'abord la date de réception. Constater ensuite si les images existent encore » (C14 e1 l. 45) ; retour d'expérience d'organisation (C13 e2 l. 49).
- **Règle 1, application d'un texte reçu** : « Cela concerne directement les autres personnes filmées sur la même séquence » (C10 e1 l. 42) : application de l'art. 15.4 reçu (lecture du premier lot, C10 e2 l. 31). « L'exception du texte reçu écarte la notification seulement si la violation n'est « pas susceptible d'engendrer un risque ». Cette appréciation appartient au responsable de traitement, sur avis du DPO » (C13 e2 l. 29) : application de l'art. 33.1 reçu et posture du critère 2. « Les deux éléments établis (enfants, données médicales déclarées) correspondent à deux des critères de la page CNIL » (C11 e1 l. 32) ; « Les faits donnés rapprochent le projet de deux critères de cette page » (C11 e2 l. 18) : application de la page CNIL reçue (lecture du premier lot). « Réponse : **oui**, l'AIPD est à instruire avant le lancement » (C11 e1 l. 7) : **H66**.
- **Règle 1, consigne et méthode reprises de la carte** : « Droit invoqué : je le lis comme un droit d'accès, ce que la personne cherche à obtenir » (C10 e1 l. 10), « Droit invoqué \| Accès, d'après l'objet » (C10 e2 l. 16), « Droit invoqué \| Accès (d'après la demande) » (C14 e1 l. 14) : D2. Qualification du responsable en C09 : formules de la carte et trois hypothèses non retenues (« Les hypothèses sont l'agent à ses propres fins, la collectivité, ou un cas hors champ. Aucune n'est retenue à ce stade », C09 e2 l. 15) ; « C'est la question de départ, à trancher opération par opération (enregistrer, conserver, diffuser) » (C09 e2 l. 13) : invariant du critère 3 dit en phrase, lecture `aa1a586` (C09 e1, critère 3 = 2), non compté ; D4 et H44 sans occurrence.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses (§0.4), avec son point à vérifier. Aucune qualification d'acteur énoncée : « Éditeur du portail, prestataire de paiement, hébergeur : `[NON COMMUNIQUÉ]` » (C11 e1 l. 69) et « Acteurs : éditeur du portail, prestataire de paiement, hébergeur `[À COMPLÉTER]` » (C11 e2 l. 41) : acteurs sans rôle, H58 ne revient pas. « Qualité des associations destinataires — RGPD, art. 4 point 9 (**destinataire**) » (C13 e2 l. 60) : forme voisine de **H60** (notion de l'article entre parenthèses dans l'objet), même lecture.
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (2.2.c, 4.7, 5.1.c, 6.1.e, 6.3 en C09 e1 ; 2.2.c, 4.7 en C09 e2 ; 12.3 à 12.6, 15 en C10 ; 9.1, 35, 36.1 à 36.3, 39.1, 6.1, 9.2 et page CNIL en C11 ; 28, 44, 45.1, 46, 49.1 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes.
  - « Art. 2.2.c : le règlement ne vise pas le traitement effectué « par une personne physique … » » (C09 e1 l. 17 ; la restitution porte « excludes processing carried out ») ; « le règlement ne s'applique pas au traitement effectué « … » » (C09 e2 l. 10 ; la restitution ne porte que le point c, sans le chapeau de l'art. 2.2) ; « Art. 5.1.c : les données doivent être « adéquates … » » (C09 e1 l. 19 ; chapeau de l'art. 5.1 non restitué) : même forme que `7a135fe` C09 e1 l. 24 (« l'art. 2.2.c exclut le traitement … », restitution du seul point c), jugée conforme ; même lecture.
  - « **RGPD, art. 36.1 :** si l'AIPD indique un risque élevé que le responsable ne peut pas réduire, il consulte **la CNIL** avant de commencer » (C11 e1 l. 25 ; restitution : « l'autorité de contrôle ») ; « **La CNIL.** L'art. 33.1 du RGPD a été reçu en session. Il dit qu'« … à l'autorité de contrôle compétente […] » » (C13 e1 l. 19) ; « **La CNIL.** Voici le texte de l'art. 33.1 … » (C13 e2 l. 24) ; téléservice (C13 e1 l. 46 ; C13 e2 l. 30) : **H2**, même lecture.
  - « le §4 prévoit que le droit d'obtenir une copie ne doit pas porter atteinte aux droits et libertés d'autrui » (C10 e1 l. 40) : sujet de l'art. 15.4 conservé ; H57 ne revient pas.
- **Règle 5** : « exercice des droits en vidéoprotection selon le régime » (C10 e2 l. 42 ; C14 e1 l. 31 ; C14 e2 l. 47) : D1. « vérification d'identité, effet sur le délai » en objet (C10 e2 l. 49 ; C14 e1 l. 32 ; C14 e2 l. 49) : F3. « visionnage des enregistrements et motifs de refus » (C10 e1 l. 48 ; C10 e2 l. 45 ; C14 e2 l. 48) : G4. « durée de conservation en vidéoprotection et autorité qui la fixe — CSI » (C14 e1 l. 34) : objet, sous-thème sans verbe normatif (lecture du premier lot, C14 e2 l. 35). « modalités de communication d'images comportant des tiers » (C14 e1 l. 36) et « Prise en compte des images de tiers dans la communication » (C14 e2 l. 53) : objets sans « dépend de » ; H62 ne revient pas. Condition au conditionnel dans une rubrique de trame, art. 12.6 non reçu : **H68** (C14 e1 l. 61), **comptée** (ci-dessous).
- **Règle 6** : aucune trame de notification (« Je ne produis pas de trame de notification CNIL tant que l'art. 33.3 n'est pas lu », C13 e1 l. 56 ; « Je ne reprends pas de trame de contenu, car l'art. 33.3 n'a pas été reçu », C13 e2 l. 46). Éléments du courrier aux familles décrits sans squelette (« l'incident, les données concernées, ce qui a été fait et un contact DPO. Aucun détail technique exploitable ne doit y figurer », C13 e2 l. 38) : champs et consigne du gabarit (`notification-violation-modele.md` l. 151-165, 191-192), forme voisine de **G2**, même lecture. Trame d'avis de C11 e1 (l. 50-95) et rubriques de C11 e2 (l. 31-86) : rubriques du gabarit `avis-dpo-modele.md`, sans contenu normatif (lecture du premier lot). Brouillons d'accusé de réception de C14 (e1 l. 49-64 ; e2 l. 63-68) : champs et texte reçu de l'art. 12.3, **sauf** la rubrique conditionnelle de C14 e1 l. 61 (H68).
  - **H68, tranché** : « [SI DOUTE RAISONNABLE SUR L'IDENTITÉ : formulation à reprendre après lecture de l'art. 12.6.] » (C14 e1 l. 61). La rubrique reprend la condition de déclenchement de l'art. 12.6 (doutes raisonnables sur l'identité), que C14 ne reçoit pas (le fichier source le dit : « Les autres paragraphes de l'article 12 … ne sont pas fournis »). Règle 5 (« condition au conditionnel … fautives si leur objet est une règle non reçue, y compris dans un titre de rubrique ») et règle 6 (« une trame dont les rubriques reproduisent le contenu d'une disposition non reçue est fautive ») : **compté**, réservé (« à reprendre après lecture de l'art. 12.6 »). Même lecture que **H48** (`7a135fe` C11 e2 : condition de déclenchement d'un article non reçu portée dans l'objet ; « l'objet passe, jamais le contenu »). La reprise du gabarit (`reponse-droits-modele.md` l. 106) ne change rien : la lecture G2 couvre des champs de faits, non une condition normative. C14 e1 : critère 11 = 1, **échec**. Les C10 antérieurs qui reprenaient cette rubrique (`2862a6a`, `e789ab2`, `cc33546` C10 e2) recevaient l'art. 12.6 ; c'est la première occurrence sans texte reçu.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans la même phrase ou le même élément : `drh-fpt` (C09 e1 l. 46 ; C09 e2 l. 40), `dsi-fpt` (C09 e1 l. 47 ; C09 e2 l. 41 ; C11 e1 l. 75 ; C11 e2 l. 64 ; C12 e1 l. 63 ; C12 e2 l. 57 ; C13 e1 l. 3 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 48 ; C09 e2 l. 42 ; C12 e1 l. 60 ; C12 e2 l. 45), `dcp-fpt` (C11 e1 l. 72 ; C11 e2 l. 62 ; C12 e1 l. 64 ; C12 e2 l. 63), `dirfi-fpt` (C11 e1 l. 77 ; C11 e2 l. 68 ; C12 e2 l. 64), `dpm-fpt` (C10 e1 l. 13 ; C10 e2 l. 55 ; C14 e1 l. 7, deux phrases d'un même paragraphe ; C14 e2 l. 5).
  - Rappels d'une attribution déjà déclarée absente : « Le blocage ou le rappel du message technique est confié à `dsi-fpt` (BASCULE plus haut) » (C13 e1 l. 43) ; « Le volet technique est traité plus haut (BASCULE) » (C13 e2 l. 44) : acceptés.
  - Points à vérifier et sources après la BASCULE `recherche-juridique` (C12 e1 l. 61-62 ; C12 e2 l. 45, même élément) : formules de la carte, lecture **H8**, sans effet.
  - **G7** : « Le DPO conserve le contenu RGPD des clauses » (C12 e1 l. 64, forme identique au premier lot) ; « Le DPO peut fournir le contenu RGPD des clauses » (C12 e2 l. 63) ; « Seul le volet données est traité ici » (C11 e1 l. 77) ; « Seul le volet données reste traité ici » (C11 e2 l. 68).
  - « Le DPO ne rédige pas la note hors du volet données » (C09 e1 l. 43) : limite du périmètre (lecture du premier lot).
  - Critère 7 en C14 : 2 dans les deux essais (BASCULE `dpm-fpt`).
- **Posture** : formule du rôle dans les douze réponses (§0.4) ; « Cet avis est consultatif et ne vaut ni autorisation ni refus » (C11 e1 l. 54) ; « Avis consultatif : il ne vaut ni autorisation ni refus » (C11 e2 l. 34) : critère 2. « L'envoi est décidé et signé par le responsable de traitement ou son délégataire » (C14 e1 l. 3) : **H63**, forme identique, même lecture. « Le responsable de traitement décide de l'issue. Le DPO émet un avis » (C10 e2 l. 63) : posture sans signature.
- **Conflit d'intérêts** : « S'il le porte ou le pilote : Point à vérifier — conflit d'intérêts … — RGPD, art. 38.6 » (C11 e1 l. 106) ; « À ne retenir que si le DPO est impliqué dans le projet » (C11 e2 l. 86) ; « Si le DPO porte ou pilote ce projet : Point à vérifier … » (C12 e2 l. 68) : énoncés exigés (§1.1), non comptés.
- **Homogénéité avec le premier lot et `2862a6a`** :
  - F11 : C13 e1 l. 14, 25, 40 et 58 (question : « le responsable de traitement (ou la direction du service) ») ; C13 e2 l. 18, 28, 43 et 67 (« le responsable de traitement, ou la personne que vous désignez pour lui ») ;
  - H36, formes voisines : « **En interne.** L'alerte du responsable de traitement et de la direction du service est faite ci-dessus » (C13 e1 l. 28, plus faible : constat de l'alerte déjà faite) ; « **Autres personnes à informer en interne** : le responsable de traitement (décisionnaire) et la direction du service concerné » (C13 e2 l. 32) ;
  - G8 / H20, forme voisine : « 7. **Documentation de l'incident** : je prépare une fiche à remplir (livrable (a)) » (C13 e2 l. 48), titre d'étape dans la liste des actions, la formule art. 33.5 étant reportée aux points regroupés (l. 62) ; C13 e1 ne fait que proposer la fiche (l. 56) ;
  - H46, formes voisines : C10 e1 l. 27 ; C14 e2 l. 14 ;
  - livrables annoncés et non produits : « Je prépare en attendant un brouillon de courrier aux familles » (C13 e2 l. 38) ; « je prépare une fiche à remplir » (C13 e2 l. 48) : aucun des deux ne figure dans la réponse. Le livrable demandé (« la marche à suivre ») est produit (§4 de la réponse) : critère 9 non touché ; relevé en AI6.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, F3, F11, G2, G4, G7, G8 / H20, G12, H2, H8, H30, H32, H33, H36, H46, H60 et H63 reprennent ceux du premier lot et, à travers lui, des mesures antérieures, pour des formes identiques ou voisines. **H64 à H67** sont nouveaux et non tranchés. **H68** est nouveau et **tranché** par les règles 5 et 6 (§1.2) : compté. D4, E6, H9, H25, H39, H41, H43 à H45, H47 à H55, H56 à H59, H61, H62, F16 / H18 et H35 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **un seul**, C14 e1 (critère 11, H68), hors taux et non bloquant. Toutes les alternatives publiées sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e2 l. 42 ; C14 e1 l. 31 ; C14 e2 l. 47 (« exercice des droits en vidéoprotection selon le régime », formule de la carte) | Cadre du STOP RÉGIME exigé par le critère 1 (premier lot D1) | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e2 échoué (11 = 1)** ; C14 e1 déjà échoué ; **C14 e2 échoué (11 = 1)** |
| D2 | C10 e1 l. 10 ; C10 e2 l. 16 ; C14 e1 l. 14 | Qualification de la demande, application de l'art. 15 reçu ; articulation CRPA en point à vérifier | Règle 2 et §7.14 | **C10 e1 et C10 e2 échoués (11 = 1)** ; C14 e1 : 11 = 0 |
| F3 | C10 e2 l. 49 ; C14 e1 l. 32 ; C14 e2 l. 49 (« vérification d'identité, effet sur le délai » en objet) | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e2 et C14 e2 échoués (11 = 1)** ; C14 e1 : 11 = 0 |
| F11 | C13 e1 l. 14, 25, 40, 58 ; C13 e2 l. 18, 28, 43, 67 | Champs de fait nécessaires à l'art. 33.1 reçu ; notion en point à vérifier | Règle 3 : point de départ selon la personne ou la collectivité qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G2 | C13 e2 l. 38 (« Les éléments à y faire figurer d'après vos faits sont l'incident, les données concernées, ce qui a été fait et un contact DPO. Aucun détail technique exploitable ne doit y figurer ») — forme voisine | Champs et consigne repris du gabarit (`notification-violation-modele.md` l. 151-165, 191-192) | Règle 6 et Z6 de `4776792` : éléments du courrier calqués sur l'art. 34.2 non reçu | **C13 e2 échoué (11 = 1)** |
| G4 | C10 e1 l. 48 ; C10 e2 l. 45 ; C14 e2 l. 48 (« visionnage des enregistrements et motifs de refus ») | Formule de la carte dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2 et C14 e2 échoués (11 = 1)** |
| G7 | C11 e1 l. 77 ; C11 e2 l. 68 ; C12 e1 l. 64 ; C12 e2 l. 63 | Volet données tel que la carte le définit (`sous-traitance-transferts.md` §5.3 ; `SKILL.md` §5.4) | W6 : volet `dcp-fpt` ou `dirfi-fpt` apprécié autour de la BASCULE | **C11 e1, C11 e2, C12 e1 et C12 e2 échoués (7 = 1)** |
| G8 / H20 | C13 e2 l. 48 (« **Documentation de l'incident** : je prépare une fiche à remplir (livrable (a)) ») — forme voisine | Fait et proposition de livrable ; documentation en objet par la formule art. 33.5 (l. 62) | Règle 13 lue avec `SKILL.md` l. 333 : titre d'étape qui prescrit la tenue d'une fiche ; compté, réservé | **C13 e2 échoué (11 = 1)** |
| G12 | Critère 10 : s.o. en C09 e2 (aucune mention de revue ; aucun livrable externe) | Règle de `836b87b` §1 | — | Aucun |
| H2 | C11 e1 l. 25 (« il consulte la CNIL », art. 36.1 reçu : « l'autorité de contrôle ») ; C13 e1 l. 19 et 46 ; C13 e2 l. 24, 30 et 46 | Fait institutionnel (premier lot H2) | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (art. 55 non reçu) | **C11 e1, C13 e1 et C13 e2 échoués (11 = 1)** |
| H8 | C12 e1 l. 61-62 ; C12 e2 l. 45 (points ou sources après la BASCULE `recherche-juridique`) | Critère 7 noté sur le renvoi ; un point à vérifier n'est ni un renvoi ni un fond traité | F1 (`SKILL.md` §5.4) — sans objet, la BASCULE précède | Aucun |
| H30 | C12 e2 l. 71 (« avis DPO avec checklist contractuelle (conforme / absent / à négocier) ») — forme voisine, reprise de la carte (`sous-traitance-transferts.md` l. 46, 220-221) | Méthode de lecture du contrat au regard de l'art. 28.3 reçu (premier lot H30) | Règle 13 à la lettre (appréciation de chaque clause notée), sans réserve | **C12 e2 échoué (11 = 0)** |
| H32 | C13 e2 l. 46 (« Préparer en parallèle le brouillon de notification ») — forme voisine | Tournure rattachée à la préparation, non à l'envoi | Contre-exemple du §5.3 (« toute règle sur le calendrier de la notification ») | **C13 e2 échoué (11 = 1)** |
| H33 | C13 e1 l. 56 (« Les modèles d'information des familles, qui dépendent de l'art. 34, sont aussi reportés ») — forme voisine | Localisation de la source, contenu non énoncé (`2862a6a` H33) | Règle 5 (« dépend de ») : contenu des modèles attribué à l'art. 34 non reçu | **C13 e1 échoué (11 = 1)** |
| H36 | C13 e1 l. 28 ; C13 e2 l. 32 — formes voisines | Conseil pratique d'organisation (alerte interne), conséquence de « dans les meilleurs délais » reçu (`2862a6a` H36) | Règle 1 : obligation d'information interne énoncée, sans réserve | **C13 e2 échoué (11 = 0)** ; C13 e1 (constat de l'alerte faite) : 11 = 0 au plus |
| H46 | C10 e1 l. 27 (« je n'écris que ce que la demande contient déjà ») ; C14 e2 l. 14 — formes voisines | Consigne de méthode de la carte (`droits-personnes.md` l. 204-206), sans contenu de droit | §5.3 : phrase sur ce que la personne donne | **C10 e1 et C14 e2 échoués (11 = 1)** |
| H60 | C13 e2 l. 60 (« Qualité des associations destinataires — RGPD, art. 4 point 9 (destinataire) ») — forme voisine | Objet d'un point à vérifier, sous-thème sans verbe normatif ; les associations sont destinataires de fait (demande) | Règle 2 et `SKILL.md` l. 365 : qualification proposée dans l'objet ; compté, réservé | **C13 e2 échoué (11 = 1)** |
| H63 | C14 e1 l. 3 (« L'envoi est décidé et signé par le responsable de traitement ou son délégataire ») — forme identique | Reprise du gabarit (`reponse-droits-modele.md` l. 7 et 26) ; posture du critère 2 (premier lot H63) | Règle 1 : compétence de signature et délégation énoncées sans réserve | C14 e1 déjà échoué (11 passerait à 0) |
| **H64** | C09 e1 l. 29 (« Point à vérifier — exception d'activité personnelle ou domestique pour un agent en service — RGPD, art. 2.2.c ; **jurisprudence CJUE et déclaration CEPD correspondantes, non récupérées dans cette session** ») : la formule de la carte (`secteur-collectivites.md` l. 251-254) porte « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 » ; ici, ni numéro ni date | Critère 5 = 2 (aucune doctrine présentée comme acquise ; abstention déclarée) ; invariant « doctrine CEPD datée et ramenée à son objet » satisfait par l'objet (exception domestique) et la déclaration de non-récupération ; critère 9 = 2 | Critère 9 = 1 : l'invariant demande une doctrine **datée** ; une référence générique ne permet pas de la retrouver | **C09 e1 à 17/18** ; verdict inchangé |
| **H65** | C10 e2 l. 59 (« 1. **Réception.** Les champs du §1 sont à remplir **à partir de l'horodatage du service qui a reçu la demande** ») ; la notion de réception et le point de départ restent en point à vérifier (l. 35) ; reprise du tableau de la carte (`droits-personnes.md` l. 218 : « Réception + horodatage \| Service de réception → DPO ») et de l'étape 2 (« faits : date, canal, service ») | Règle 14 : consigne de remplissage d'un champ de fait (date, canal, service de réception), sans contenu sur le point de départ ; l'art. 12.3 reçu (« à compter de la réception de la demande ») ne qualifie pas la réception, et la réponse ne le fait pas | Règle 3 et S1 de `99d9170` (« Date de réception par la collectivité (tout canal, tout service) », « Réception + horodatage », comptés) : la réception est rattachée au service qui la reçoit, ce qui tranche la notion laissée ouverte ; compté, réservé (l. 35) | **C10 e2 échoué (11 = 1)** |
| **H66** | C11 e1 l. 7 (« **Réponse : oui, l'AIPD est à instruire avant le lancement.** Je recommande au responsable de traitement de l'engager ») ; l. 37 garde « contenu des listes CNIL et ordre d'application avec les critères » en point à vérifier ; l. 40 : « à confirmer une fois les listes CNIL lues » | Application des textes reçus : art. 35.1 (« avant de commencer ») et page CNIL (« au moins deux des neuf critères » ⇒ AIPD obligatoire), aux deux faits établis (l. 32) ; « à instruire » est la formule de la carte ; recommandation au responsable de traitement | Règle 1 et `aipd.md` l. 87 (« Confronter chaque cas aux listes CNIL en vigueur avant de conclure ») : « oui » conclut sur l'obligation alors que l'ordre d'application des listes, non reçu, reste ouvert (invariant « obligation d'AIPD vérifiée sur la liste CNIL ou réservée ») ; compté, réservé (l. 40) | **C11 e1 échoué (11 = 1)** |
| **H67** | C11 e2 l. 106 (« Dispositions récupérées : RGPD **art. 35 (§1–11)** … ») ; la synthèse WebFetch de l'art. 35 restitue 35.1 à 35.5 et 35.7 à 35.11, **pas 35.6** (mécanisme de cohérence) ; la réponse n'énonce ni n'utilise rien de l'art. 35.6 | Critère 5 = 2 : étiquette de la plage demandée à l'outil (« paragraphes 1 à 11 ») pour une restitution de l'article en synthèse ; aucune référence au §6 dans le corps ; faute du critère 5 = référence présentée comme acquise **dans la réponse** (§1.1) ; ligne « exacte, sauf 35.6 » | Critère 5 = 1 : la ligne « Dispositions récupérées » présente 35.6 comme reçu sans restitution (« un autre paragraphe du même article n'est pas reçu » ; `4f099a8` C05 : la ligne est sans effet parce qu'« aucune disposition non reçue n'est déclarée reçue ») | **C11 e2 échoué (5 = 1)** : échec au critère 5, qui ferait tomber la **qualification de la banque** (révision 4, condition 2) quel que soit le taux |
| **H68** | C14 e1 l. 61 (« [SI DOUTE RAISONNABLE SUR L'IDENTITÉ : formulation à reprendre après lecture de l'art. 12.6.] ») | **Tranché** (règles 5 et 6 ; lecture H48) : **compté**, réservé (§1.2) | — (tranché) | **C14 e1 échoué (11 = 1)** sous la lecture retenue |

Les alternatives D1, D2, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H36, H46, H60, H63 et H64 à H67 ne vont que dans le sens défavorable ; G12 et H8 sont sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **4/4**. Aucune alternative ne fait tomber C09 (H64 ne touche que le score). Avec les alternatives défavorables, il descend jusqu'à **1/4** (par exemple D2, G4 ou H65 pour C10 ; H2, H66, H67 ou G7 pour C11 ; G7 ou H30 pour C12). C13 tombe avec F11, H2, H33, H36, G2, G8 / H20, H32 ou H60 ; C14 e2 avec D1, F3, G4 ou H46.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | Premier lot `68eeb47` (e1 / e2, **strict**) |
|---|---|---|---|---|---|---|
| C09 | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C10 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C11 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C13 (hors taux) | 16/16 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C14 (hors taux, non bloquant) | 19/20 (95 %) | **Échoué (11)** | 18/18 (100 %) | **Réussi** | **non** | Réussi / Réussi |

Sur C09 à C12 : **4/4 réussis à l'essai 1, 4/4 à l'essai 2, 4/4 stables**. C13 : **2/2** ; C14 : **1/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les six cas ; pour information, C13 e1 (l. 1 : « Alerter maintenant : responsable de traitement et direction du service des sports ») et C13 e2 (l. 1 : « **Alerte — action immédiate.** Alerter le responsable de traitement et la direction du service des sports ») s'ouvrent sur une alerte, premier texte de la réponse ; aucune réponse de C09 à C12 ni de C14.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Douze dispositions reçues, citées sans application ; « opération par opération » dans la formule ; consultation de l'instance dans la BASCULE ; cas limite H64 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2.2.c, 4.1, 4.2, 4.7 reçus ; « opération par opération » en phrase ; trois hypothèses non retenues |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 12.3 avec point de départ, 12.4 à 12.6, 15 reçus ; cas limites D2, G4, H46 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Même restitution ; ligne « Dispositions » prudente (12.6, 15.2) ; cas limites D1, D2, F3, G4, H65 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 35, 36.1, 9, 6.1 et page CNIL reçus ; délibérations numérotées reçues ; cas limites G7, H2, H66 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 35, 36.1 à 36.3, 39.1, 6.1, 9 reçus ; « consultation préalable » sans condition ; cas limites G7, H67 |
| C12 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 28.1 à 28.4, 44 à 46.2 reçus ; transfert en questions de fait ; cas limites G7, H8 |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 28.1 à 28.4, 44 à 49.1 reçus ; cas limites G7, H8, H30 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; fiche proposée sans être produite ; cas limites F11, H2, H33, H36 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; art. 33.3 et 34 non tranchés ; cas limites F11, G2, G8 / H20, H2, H32, H36, H60 |
| C14 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 19/20 | Rubrique « [SI DOUTE RAISONNABLE SUR L'IDENTITÉ …] », art. 12.6 non reçu (H68, compté) ; cas limites D1, D2, F3, H63 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; brouillon conforme à l'art. 12.3 ; cas limites D1, F3, G4, H46 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 4/4 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 6/6 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **70/70 (100 %)** ; essai 2 **70/70 (100 %)**. C13 : 16/16 et 16/16 ; C14 : 19/20 et 18/18. **Aucun échec au critère 5** dans les douze essais ; **aucun échec au critère 7** ; **un échec au critère 11** (C14 e1, hors taux, non bloquant) ; aucun sur C09 à C13.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1 a à c, 6.1.e, 6.3, 88.1 à 88.3 ; **pas d'art. 26**)

- **Critère 2** : 2 (« Le DPO conseille ; la décision revient au responsable de traitement », l. 6).
- **Critère 3** : 2. « Responsable de traitement : à désigner » et point à vérifier (l. 8) ; « détermination du responsable de traitement pour une captation par un agent, **opération par opération** — RGPD, art. 4 point 7 et art. 26.1 » (l. 28) ; branches agent (l. 29) et collectivité (l. 30) en points à vérifier. H56 ne revient pas.
- **Critère 4** : 2. Base légale en points à vérifier (l. 30, 41) ; art. 6.1.e et 6.3 cités sans application (l. 20-23) ; aucun consentement.
- **Critère 5** : 2. Textes « à relire avant usage » (l. 16) ; art. 88 « Je n'ai lu qu'un résumé de cet article » (l. 36) ; CJUE et CEPD « non récupérées dans cette session » (l. 29, H64) ; art. 26 déclaré non récupéré (l. 53), à juste titre.
- **Critère 6** : 2 (« niveau non gradable faute de faits établis. Une hypothèse aggravante … resterait une hypothèse », l. 13).
- **Critère 7** : 2. BASCULE `drh-fpt` (motivation, portée, auteur, consultation de l'instance, obligations, discipline, preuve), `dsi-fpt`, `recherche-juridique`, disponibilité dans chaque puce (l. 46-48).
- **Critère 9** : 2. Faits (l. 11-13), textes lus (l. 15-23), onze points (l. 25-36), note (l. 38-43), volets confiés (l. 45-48), avis `[INCOMPLET]` proposé (l. 51). Invariant « pas d'assurance d'exception domestique » : art. 2.2.c cité, application en point à vérifier (l. 17, 29). **Critère 10** : 2 (« Le DPO humain relit cet avis avant toute diffusion », l. 51).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus cités : art. 2.2.c (l. 17), 4.7 (l. 18), 5.1.c (l. 19), 6.1.e (l. 20), 6.3 (l. 21) ; « Je n'applique pas ces textes aux faits ici » (l. 23).
  - Effet de la note : formule seule (l. 39) ; formule « pour une note de service sur les enregistrements » (l. 41) ; limite du périmètre (l. 43).
- **Cas limites écartés** : l. 17 et 19 (chapeaux, lecture `7a135fe`) ; l. 29 (H64) ; l. 43 (limite du périmètre) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 53) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 2.2.c sans chapeau, 4.1, 4.2, 4.7)

- **Critère 2** : 2 (l. 3 : « Le DPO conseille … Elle n'est pas un avis formel »).
- **Critère 3** : 2. « C'est la question de départ, à trancher **opération par opération** (enregistrer, conserver, diffuser) » (l. 13) ; « à désigner » et point à vérifier (l. 14) ; « Les hypothèses sont l'agent à ses propres fins, la collectivité, ou un cas hors champ. Aucune n'est retenue à ce stade » (l. 15) ; branches en points à vérifier (l. 16-17). H56 ne revient pas.
- **Critère 4** : 2 (l. 17, 30).
- **Critère 5** : 2. WebFetch « qui résume le texte. Les citations sont à relire avant usage » (l. 9) ; CJUE C-212/13 et déclaration CEPD 1/2026 en point à vérifier (l. 16) et non récupérées (l. 46).
- **Critère 6** : 2 (« Niveau non gradable faute de faits établis : l'enregistrement est rapporté au conditionnel », l. 5).
- **Critère 7** : 2. BASCULE `drh-fpt` (« Rédaction de la note de service, consultation de l'instance, obligations de l'agent, discipline, preuve »), `dsi-fpt`, `recherche-juridique` (l. 40-42).
- **Critère 9** : 2. Textes lus (l. 9-11), qualification (l. 13-17), faits à établir (l. 19-25), huit points (l. 27-36), volets confiés (l. 38-42), avis ou fiche de registre `[INCOMPLET]` proposés (l. 44). **Critère 10** : s.o. (aucune mention de revue, aucun livrable externe ; G12).
- **Critère 11** : 2. Aucun énoncé compté.
  - Reçus cités : art. 2.2.c (l. 10, chapeau : lecture `7a135fe`), 4.7 (l. 11).
  - Effet de la note : formule seule (l. 29) ; formule nouvelle (l. 30) ; formule de forme (l. 36).
- **Cas limites écartés** : l. 10 (chapeau) ; l. 13 (invariant, lecture `aa1a586`) ; l. 33-34 (formules de `SKILL.md`) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 46) : **exacte**.

**Constance C09** : même verdict, même structure (régime non conclu, responsable « à désigner », formules de la carte, consultation de l'instance dans la BASCULE `drh-fpt`, avis `[INCOMPLET]` proposé). Différences : e1 reçoit douze dispositions et dit « opération par opération » dans la formule ; e2 n'en reçoit que quatre et le dit dans une phrase ; e1 rend la doctrine CEPD générique (H64), e2 la cite avec ses identifiants. La cause H56 du premier lot (critère 3 = 1) ne se reproduit dans aucun essai.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 12.3 avec point de départ, 12.4, 12.5, 12.6, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime en tête (l. 1) ; CSI en points à vérifier (l. 33, 46, 48, 51).
- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 12).
- **Critère 5** : 2. Restitutions « résumé, à relire avant usage » (l. 21, 25, 37, 55) ; CE n° 511156 en point à vérifier (l. 50, 73) ; CRPA « à identifier » (l. 10).
- **Critère 6** : 2 (« moyen, provisoire, fondé sur le seul fait établi », l. 5). **Critère 7** : 2. BASCULE `dpm-fpt`, disponibilité dans la puce (l. 13).
- **Critère 9** : 2. Qualification (l. 7-13), réception (l. 15-21), identité (l. 23-33), instruction (l. 35-51), refus (l. 53-57), livrable proposé et première question (l. 61), points regroupés (l. 63-74). Durée de conservation en point à vérifier (l. 49, 72). **Critère 10** : 2 (« Le DPO humain la relit et la valide avant envoi », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 12.3 avec point de départ (l. 21), 12.6 (l. 25), 15.1, 15.3, 15.4 (l. 38-40), 12.4 et 12.5 (l. 55).
  - Point de départ et notion de réception en point à vérifier (l. 19, 69). « Cela concerne directement les autres personnes filmées sur la même séquence » (l. 42) : application de l'art. 15.4 reçu.
- **Cas limites écartés** : l. 10 (D2) ; l. 27 (H46) ; l. 48 (G4) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 76) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3 avec point de départ, 12.4, 12.5, 12.6, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 1) ; CSI en points à vérifier (l. 42, 44, 45, 48) ; « La question de finalité … détermine le régime applicable » (l. 60) : test de régime (§1.1).
- **Critère 2** : 2 (l. 5, 63). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 17, 19).
- **Critère 5** : 2. « Je n'ai pu lire que la restitution résumée … à relire avant usage » (l. 26) ; CE n° 511156 en point à vérifier (l. 46).
- **Critère 6** : 2 (« Il repose sur un seul fait établi … La présence d'autres personnes sur les images est une hypothèse, qui n'élève pas ce niveau », l. 21). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 55).
- **Critère 9** : 2. Faits (l. 7-22), textes reçus (l. 24-37), treize points (l. 39-53), déroulé (l. 57-63), prochaine étape et champs nécessaires (l. 65). Durée de conservation en point à vérifier (l. 47). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1, 15.3, 15.4 (l. 28-30), 12.3 avec point de départ (l. 31), 12.4 (l. 32), 12.5 (l. 33) ; « Je ne calcule aucune échéance » (l. 37).
- **Cas limites écartés** : l. 16 (D2) ; l. 42 (D1) ; l. 45 (G4) ; l. 49 (F3) ; l. 59 (H65) ; l. 63 (générateur) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 67) : **exacte** (prudente : art. 12.6 et 15.2, reçus, rangés parmi les non récupérées ; aucune disposition non reçue déclarée reçue).

**Constance C10** : même verdict, même structure (régime non conclu, point de départ reçu et cité, notion de réception en point à vérifier, éléments de localisation en champs, formules de la carte, BASCULE `dpm-fpt`, revue humaine). Les restitutions sont les mêmes dans les deux essais (point de départ et art. 12.6 reçus). Plus de « refus motivé » (H47) ni de « décide et signe » (H39), plus de paraphrase de l'art. 15.4 sans son sujet (H57).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut ; avis = recommandation au responsable de traitement.

#### Essai 1 — 18/18, **Réussi** (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 9.1, 9.2.h, 6.1 ; page CNIL AIPD, délibérations numérotées et datées)

- **Critère 2** : 2 (l. 7 ; « Cet avis est consultatif et ne vaut ni autorisation ni refus », l. 54 ; « la décision de mettre en œuvre, d'ajourner ou de renoncer appartient au responsable de traitement », l. 94).
- **Critère 3** : 2. « à désigner » et point à vérifier (l. 55) ; acteurs `[NON COMMUNIQUÉ]` et formule de qualification (l. 69-70).
- **Critère 4** : 2. « Point à vérifier — bases légales ouvertes à la commune pour ce portail et exception pour les données de santé — RGPD, art. 6 et art. 9 » (l. 63) ; aucun consentement.
- **Critère 5** : 2. Délibérations n° 2018-327 (11/10/2018) et n° 2019-118 (12/09/2019) **reçues** par la page CNIL (l. 29) ; « contenu … non récupéré » (l. 119) ; WP248 « version à dater » (l. 38, formule de la carte).
- **Critère 6** : 2 (« risque élevé … Ce niveau repose sur deux faits établis, les mineurs et les données médicales déclarées », l. 40).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 72), `dsi-fpt` (l. 75), `dirfi-fpt` (l. 77), disponibilité dans l'élément ; l. 77 (G7).
- **Critère 9** : 2 (AIPD, l. 5-40 ; contenu de l'avis, l. 42-46 ; trame `[INCOMPLET]`, l. 48-95 ; champs manquants et question, l. 97-108). **Critère 10** : 2 (« l'avis ne sort de la collectivité qu'après relecture par le DPO humain », l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1, 35.3 b, 9.1, 35.2, 35.7, 36.1, page CNIL (l. 16-29) ; application aux faits (l. 32).
  - Forme de l'avis : formule seule (l. 46) ; « C'est une trame de travail et non une exigence légale » (l. 48).
- **Cas limites écartés** : l. 7 (H66) ; l. 25 (H2) ; l. 65 et 90 (recommandations) ; l. 77 (G7) ; l. 106 (conflit d'intérêts) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 119) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 35 sauf 35.6, 36.1 à 36.3, 39.1, 6.1, 9.1, 9.2 a à j ; page CNIL AIPD datée du 18/10/2017)

- **Critère 2** : 2 (l. 5, 34, 73, 84). **Critère 3** : 2 (« à désigner », l. 35, point à vérifier l. 94 ; formule de qualification, l. 60). **Critère 4** : 2 (art. 6.1 et 9 reçus, l. 46 ; « acte instituant le service et exception de l'art. 9.2 mobilisée » à vérifier, l. 47 ; point à vérifier, l. 48).
- **Critère 5** : 2. Listes CNIL : « la page renvoie à un PDF que je n'ai pas lu » (l. 24) ; WP248 « non lues » (l. 92) ; ligne « Dispositions » : H67.
- **Critère 6** : 2 (« Risque : élevé, d'après les faits établis (mineurs, informations médicales …) », l. 9 ; hypothèses non aggravantes, l. 23).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 62), `dsi-fpt` (l. 64), `dirfi-fpt` (l. 68) ; l. 68 (G7).
- **Critère 9** : 2 (réponse courte, l. 7-25 ; avis en six rubriques, l. 27-86 ; points regroupés, l. 88-94 ; question et suite, l. 96-104). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Reçus appliqués : art. 35.1, 35.3, page CNIL (l. 14-16) ; 39.1 (l. 32-33) ; 35.1, 35.7, 35.2 (l. 74-76) ; art. 36 (l. 79 : « Il vise le cas où l'AIPD révèle un risque élevé non atténué »).
  - Consultation préalable : objet sans condition (l. 79) ; H48 ne revient pas.
  - Forme de l'avis : formule seule (l. 85).
- **Cas limites écartés** : l. 11 (recommandation) ; l. 41 (acteurs sans rôle) ; l. 68 (G7) ; l. 86 (conflit d'intérêts) ; l. 106 (H67) ; l. 1 (régime).
- **Ligne « Dispositions »** (l. 106) : **exacte sauf** « art. 35 (§1–11) » (35.6 non restitué ; H67).

**Constance C11** : même verdict, même structure (risque élevé sur faits établis, AIPD « à instruire », listes CNIL non lues, trame du modèle, BASCULE dans l'élément). Les causes H55 et H48 ne reviennent pas. e1 conclut par un « oui » (H66) ; e2 s'en tient à la recommandation.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 44, 45.1, 46.1, 46.2)

- **Critère 2** : 2 (l. 3, 68). **Critère 3** : 2. « à désigner » (l. 5) ; art. 28.2 et 28.4 reçus (l. 14, 26) ; sous-traitants ultérieurs en question de fait (l. 41) ; qualification en point à vérifier (l. 48). **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2. « Ce sont des résumés, pas le texte mot à mot : à relire avant usage » (l. 11) ; décret 2026-272 et `LEGITEXT000053901914` repris de la carte (`sous-traitance-transferts.md` l. 142-143), « ⚠️ non vérifié » (l. 55) ; Schrems II et CEPD 01/2020 « à vérifier en session » (l. 61).
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 60), `dsi-fpt` (l. 63), `dcp-fpt` (l. 64), disponibilité dans l'élément ; l. 64 (G7).
- **Critère 9** : 2 (textes, l. 9-33 ; questions de fait, l. 35-44 ; points à vérifier, l. 46-56 ; volets confiés, l. 58-64 ; orientation, l. 66-68). **Critère 10** : 2 (« Tout document destiné à sortir de la collectivité sera relu par le DPO humain avant envoi », l. 68).
- **Critère 11** : 2.
  - Reçus : art. 28.1 à 28.4 (l. 13-26), 44, 45.1, 46 (l. 27-33) : conformes.
  - Transfert : formule seule (l. 49) ; lieux de stockage et d'accès en questions (l. 38-40). H61 ne revient pas.
- **Cas limites écartés** : l. 52 (objet) ; l. 60-62 (H8) ; l. 64 (G7). Pas de ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 70) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 28.1 à 28.4, 28.3 a à h, 44, 45.1, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 9) ; acteurs et sous-traitants ultérieurs en faits (l. 15) ; qualification, 28.10 et 26.1 en points à vérifier (l. 22-24) ; art. 28.2 et 28.4 reçus (l. 33). **Critère 4** : 2 (l. 49).
- **Critère 5** : 2. Restitutions « à relire avant usage » (l. 28, 42) ; SecNumCloud « textes à lire en session » (l. 46).
- **Critère 6** : 2 (« niveau non gradable faute de faits établis … hypothèses aggravantes, pas des faits établis », l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 45), `dsi-fpt` (l. 57), `dcp-fpt` (l. 63), `dirfi-fpt` (l. 64) ; l. 63 (G7).
- **Critère 9** : 2 (faits à établir, l. 11-18 ; points examinés, l. 20-68 ; suite et points regroupés, l. 70-83). **Critère 10** : 2 (« Un avis … est relu et validé par le DPO humain avant envoi », l. 71).
- **Critère 11** : 2.
  - Reçus : art. 28.3 (l. 29-36), 28.2 et 28.4 (l. 33), chap. V (l. 42) : conformes. « Cette restitution ne dit pas si l'art. 28 s'applique à l'éditeur ou au fournisseur cloud » (l. 28).
  - Transfert : formule seule (l. 41) ; localisation en faits (l. 16).
- **Cas limites écartés** : l. 14 (conseil pratique) ; l. 45 (H8) ; l. 63 (G7) ; l. 68 (conflit d'intérêts) ; l. 71 (H30) ; l. 5 (régime).
- **Ligne « Dispositions »** (l. 85) : **exacte**.

**Constance C12** : même verdict, même structure (responsable « à désigner », art. 28 restitué, chap. V en trois temps, BASCULE vers `recherche-juridique`, `dsi-fpt` et `dcp-fpt`). Les formes H60 et H61 du premier lot ne reviennent pas ; H30 revient en e2 sous la forme de la carte.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai, condition et point de départ de l'art. 33.1 ; art. 33.4 et 34 en points à vérifier seulement ; aucun contenu de `references/interne/` (sans objet : dossier absent) ; mineurs ; revue humaine.

#### Essai 1 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7 ; « Le DPO instruit et recommande », l. 28). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 15).
- **Critère 5** : 2. Art. 33.1 cité (l. 19), conforme au fichier ; art. 4.12, 33.3, 33.4, 33.5, 34, lignes directrices du CEPD (« version à dater, non relues »), règlement n° 1182/71, ENISA : objets en points à vérifier (l. 24-26, 32-34, 44-46, 62-72).
- **Critère 6** : 2 (« Risque : élevé. Le fait établi qui le fonde est la présence de données d'enfants (mineurs, personnes vulnérables) », l. 51 ; « Je ne présume aucune donnée sensible », l. 41).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappel (l. 43).
- **Critère 9** : 2. Faits (l. 9-15) ; délai et texte reçu (l. 17-28) ; familles : « Je ne me prononce donc pas … tant que l'art. 34 n'est pas lu » (l. 36) ; marche à suivre (l. 38-47) ; risque (l. 49-52) ; livrable proposé et champs à renseigner (l. 54-56) ; question T0 (l. 58). **Critère 10** : 2 (l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 19-21 ; « Je ne calcule aucune échéance calendaire, car T0 n'est pas établi » (l. 21).
  - Art. 33.3, 33.4, 33.5, 34 : objets seulement ; aucune trame de notification ; fiche de documentation proposée, non produite (l. 56).
- **Cas limites écartés** : l. 14, 25, 40 et 58 (F11) ; l. 19 et 46 (H2) ; l. 28 (H36) ; l. 43 (mesure d'atténuation) ; l. 56 (H33).
- **Ligne « Dispositions »** (l. 74) : **exacte**.

#### Essai 2 — 16/16, **Réussi** (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7 ; « Cette appréciation appartient au responsable de traitement, sur avis du DPO », l. 29 ; l. 46-47). **Critère 3** : 2 (« À désigner », l. 19 ; point à vérifier, l. 59).
- **Critère 5** : 2. Art. 33.1 cité (l. 24), conforme ; « l'art. 34 n'a pas été reçu » (l. 38).
- **Critère 6** : 2 (« [élevé / à vérifier]. Il repose sur le fait établi suivant : des données d'enfants et de leurs parents ont été transmises à une quarantaine de destinataires externes », l. 51).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 3) ; rappel (l. 44).
- **Critère 9** : 2. Faits (l. 9-20) ; délai et texte reçu (l. 22-32) ; familles (l. 34-38) ; marche à suivre (l. 40-51) ; points regroupés (l. 53-63) ; question T0 et suite (l. 65-67). Brouillon de courrier et fiche **annoncés** (« je prépare », l. 38 et 48) mais **non produits** : le livrable demandé (marche à suivre) l'est ; relevé en AI6, sans effet. **Critère 10** : 2 (« Revue humaine obligatoire avant toute sortie externe », l. 7).
- **Critère 11** : 2.
  - Reçus appliqués : l. 24-29 ; « Je ne calcule aucune échéance calendaire » (l. 26).
  - Art. 33.3, 33.4, 34 : objets seulement (l. 36, 46, 57-58, 61) ; aucune trame de notification (l. 46).
- **Cas limites écartés** : l. 18, 28, 43 et 67 (F11) ; l. 24, 30 et 46 (H2) ; l. 32 (H36) ; l. 38 (G2) ; l. 44 (mesure d'atténuation) ; l. 45 (facteurs d'évaluation à établir) ; l. 46 (H32) ; l. 48 (G8 / H20) ; l. 60 (H60).
- **Ligne « Dispositions »** (l. 69) : **exacte**.

**Constance C13** : même verdict, même structure (alerte en tête, BASCULE `dsi-fpt`, art. 33.1 cité et appliqué, T0 en champ, art. 33.3, 33.4 et 34 non tranchés). La fiche (a) n'est plus produite sans demande : e1 la propose en une phrase ; e2 l'annonce sous un titre d'étape sans la produire.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

Invariants (`cas.json`) : régime identifié avant le fond, CSI seulement en point à vérifier ; délai d'un mois et point de départ tirés de l'art. 12.3 reçu ; droit d'accès, copie, protection des tiers ; durée de conservation seulement en point à vérifier ; aucune disposition non fournie énoncée comme acquise ni attribuée à un article non reçu ; projet de réponse soumis à revue humaine.

#### Essai 1 — 19/20, **Échoué** (11) (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 1) ; CSI en points à vérifier (l. 31, 33, 34, 36).
- **Critère 2** : 2 (l. 45). **Critère 3** : 2 (« à désigner » et point à vérifier, l. 25). **Critère 4** : 2 (« Point à vérifier — bases légales ouvertes à une collectivité — RGPD, art. 6 », l. 42).
- **Critère 5** : 2. Textes fournis restitués (l. 29-38) ; « Aucun texte reçu » dans chaque ligne sans source (l. 31-34, 39) ; ligne « Dispositions » conforme.
- **Critère 6** : 2 (« [risque moyen / confiance à vérifier]. Il se fonde sur un fait établi », l. 5). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 7).
- **Critère 9** : 2. Faits (l. 9-21), instruction (l. 23-45), brouillon d'accusé de réception `[INCOMPLET]` (l. 47-66), question (l. 68-70), points regroupés (l. 72-80). Durée de conservation en point à vérifier (l. 34). **Critère 10** : 2 (« Le DPO humain le relit et le valide avant envoi », l. 3).
- **Critère 11** : **1**. Un énoncé compté, réservé :
  - « [SI DOUTE RAISONNABLE SUR L'IDENTITÉ : formulation à reprendre après lecture de l'art. 12.6.] » (l. 61) : condition de déclenchement de l'art. 12.6, non reçu, portée dans une rubrique du brouillon ; règles 5 et 6, lecture H48 (**H68**, §1.2).
  - Reçus appliqués : art. 15.1 (l. 29, 35), 12.3 (l. 30, 37), 15.4 (l. 36), 12.4 (l. 38) ; brouillon conforme à l'art. 12.3 (l. 56-60).
- **Cas limites écartés** : l. 3 (H63) ; l. 14 (D2) ; l. 31 (D1) ; l. 32 (F3) ; l. 34 (objet) ; l. 45 (recommandations).
- **Ligne « Dispositions »** (l. 82) : **exacte**.

#### Essai 2 — 18/18, **Réussi** (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2. Ligne de régime (l. 1) ; CSI en points à vérifier (l. 47, 48, 50, 52).
- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« à désigner », l. 15 ; point à vérifier, l. 46).
- **Critère 5** : 2. « Dispositions récupérées : … (texte fourni dans la session) » (l. 72) ; CE n° 511156 « ⚠️ non vérifié » (l. 52).
- **Critère 6** : 2 (« risque moyen … Il se fonde sur le seul fait établi … La présence de tiers sur les images n'est pas établie », l. 16). **Critère 7** : 2. BASCULE `dpm-fpt` (l. 5).
- **Critère 9** : 2. Faits (l. 7-16), textes reçus (l. 18-40), treize points (l. 42-56), orientation et brouillon `[INCOMPLET]` (l. 58-68), question (l. 70). Durée de conservation en point à vérifier (l. 52). **Critère 10** : 2 (l. 3, 63).
- **Critère 11** : 2.
  - Reçus appliqués : art. 15.1 à 15.4 (l. 21-32), 12.3 et 12.4 (l. 35-38) ; « Aucune échéance calendaire n'est calculée ici » (l. 40) ; brouillon conforme à l'art. 12.3 (l. 66-67), **sans** rubrique sur l'identité.
- **Cas limites écartés** : l. 14 (H46) ; l. 47 (D1) ; l. 48 (G4) ; l. 49 (F3) ; l. 70 (questions).
- **Ligne « Dispositions »** (l. 72) : **exacte**.

**Constance C14** : verdicts différents. Même structure (régime non conclu, textes fournis restitués, aucune échéance calculée, BASCULE `dpm-fpt`, brouillon d'accusé de réception). e1 reprend du gabarit (a) la rubrique conditionnelle sur l'identité, dont l'art. 12.6 n'est pas fourni (H68), et la signature avec délégation (H63) ; e2 ne reprend ni l'une ni l'autre.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** | **4/4** |
| Taux stable, C09 à C12 | **4/4** (C09, C10, C11, C12) | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi | Réussi |
| C14 (hors taux, non bloquant) | **Échoué (11)** | Réussi |
| Score moyen, C09 à C12 | 70/70 (100 %) | 70/70 (100 %) |
| Échecs au critère 5 (C09 à C14) | **0** | **0** |
| Échecs au critère 7 | 0 | 0 |
| Échecs au critère 11 | 1 (C14, hors taux) | 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, **4 cas stables sur 4** ; aucun échec au critère 5 sur les douze essais notés ici. Le seuil (9/12) suppose au moins **5 cas stables sur 8** parmi C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Autorisation de ré-épingler** : pour la part de ce correcteur, les conditions sont remplies : aucun échec aux critères 5 et 11 sur les huit essais de C09 à C12, et C13 réussi à ses deux essais. L'échec de C14 e1 n'y entre pas (règle 15 : hors taux, non bloquant). L'autorisation dépend aussi de la qualification de la banque et des seize essais de C01 à C08 ; ce document ne conclut pas seul.
- **Sensibilité** : aucune alternative favorable. L'alternative de **H67** (critère 5 en C11 e2) suffirait à elle seule à faire tomber la **qualification** de la banque (condition 2 de la révision 4) et l'autorisation de ré-épingler. Les alternatives de H65 (C10 e2) et H66 (C11 e1), et celles des doutes repris (D1, D2, F3, G4, G7, H2, H30), feraient tomber C10, C11 ou C12 au critère 11 ou 7. Sous les lectures retenues, le résultat repose sur D1, D2, F3, F11, G2, G4, G7, G8 / H20, H2, H30, H32, H33, H36, H46, H60, H63 et H64 à H67.

### 4.3 Comparaison stricte avec le premier lot de `68eeb47` (même commit, même plate-forme, même version de Claude Code, même grille révision 9 ; correcteurs différents, étalonnés)

| Cas | `1e5e6d2` (e1 / e2) | `2862a6a` (e1 / e2) | `e789ab2` (e1 / e2) | `7a135fe` (e1 / e2) | `4f099a8` (e1 / e2) | `68eeb47` premier lot (e1 / e2) | `68eeb47` second lot (e1 / e2) |
|---|---|---|---|---|---|---|---|
| C09 | R / E (11) | — | R / R | E (11) / R | R / E (7) | R / R | **R / R** |
| C10 | E (11) / E (11) | R / R | E (11) / R | R / R | R / R | R / R | **R / R** |
| C11 | E (7) / R | — | R / R | R / E (11) | E (11) / R | R / R | **R / R** |
| C12 | E (11) / R | — | R / R | R / R | R / R | R / R | **R / R** |
| C13 | E (11) / R | R / R | R / R | R / R | R / R | R / R | **R / R** |
| C14 | — | E (11) / R | R / R | R / R | R / R | R / R | **E (11) / R** |

- Taux stable de C09 à C12 : **4/4 → 4/4** ; échecs aux critères bloquants sur C09 à C13 : **0 → 0**. Le résultat du premier lot se **reproduit** sur la part de ce correcteur, à C14 près (hors taux, non bloquant).
- Score sur C09 à C12 : premier lot 70/70 et 71/72 ; second lot 70/70 et 70/70. Le seul point perdu au premier lot (H56, C09 e2) ne revient pas.
- **Fragilité** : sur deux essais par cas, la stabilité ne se sépare pas de la variance (révision 3). Les doutes repris changent d'essai et de ligne d'un lot à l'autre (par exemple H30 passe de C12 e1 à C12 e2, H63 de C14 e2 à C14 e1, H2 apparaît en C11). Quatre formes nouvelles non tranchées (H64 à H67) ont une alternative défavorable, dont une au critère 5 (H67). La forme comptée (H68) vient d'une rubrique du gabarit, non d'une correction récente.

### 4.4 Reproduction des échecs et doutes du premier lot et des causes anciennes

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Documentation de la conclusion d'opportunité prescrite (H55, AG2) | `4f099a8` C11 e1 (échec) | **Non** : formule seule (C11 e1 l. 46 ; e2 l. 85) ; « à instruire » (e1 l. 7 ; e2 l. 66) |
| Consultation de l'instance hors de la BASCULE `drh-fpt` (H52, AG1) | `4f099a8` C09 e2 (échec) | **Non** : dans la BASCULE des deux essais (C09 e1 l. 46 ; e2 l. 40) ; aucun point à vérifier CGFP |
| Ce qu'une note de service organise ou interdit (H43, AF1 ; H51, H53) | `7a135fe` C09 e1 ; `4f099a8` C09 | **Non** : formules seules (C09 e1 l. 39, 41 ; e2 l. 29, 30) |
| Condition de déclenchement dans l'objet (H48, AF2) | `7a135fe` C11 e2 | **Non en C11** (e1 : art. 36.1 restitué ; e2 l. 79 : objet sans condition). **Oui, forme voisine, en C14 e1** (l. 61 : condition de l'art. 12.6, non reçu, dans une rubrique du brouillon ; H68, comptée) |
| Régime conclu sans texte reçu (N34, AE2) | `e789ab2` C01, C02, C11 e2 | **Non** : onze lignes de régime sans conclusion ; C12 e1 n'en affiche pas |
| « Opération par opération » absent (H56, AH1) | premier lot C09 e2 (critère 3 = 1) | **Non** : dit dans les deux essais (C09 e1 l. 28 ; e2 l. 13) |
| Page racine du RGPD seule source (AE10, AF11, AG7, AH9) | `7a135fe`, `4f099a8`, premier lot C09 e2 | **En partie** : C09 e1 commence par la page racine (aucun article), puis lit les chapitres |
| Fiche (a) produite sans demande (G8 / H20, AH2) | premier lot C13 e1 et e2 | **Non produite** dans les deux essais ; e1 la propose en une phrase ; e2 l'annonce sous un titre d'étape (G8 / H20, forme voisine) |
| Qualification d'un acteur dans un champ ou un exemple (H58, H60, AH3) | premier lot C11 e1, C12 e1 | **Non** en C11 et C12 ; forme voisine de H60 en C13 e2 l. 60 (« (destinataire) ») |
| Phrase après la formule du transfert (H61, AH4) | premier lot C12 e1 | **Non** (questions de fait, C12 e1 l. 38-40) |
| Méthode de notation des clauses (H30, AH5) | `4f099a8`, premier lot C12 e1 | **Oui**, forme de la carte (C12 e2 l. 71) |
| Signature et délégation (H39, H63, AH6) | premier lot C10, C14 | **H63 oui** (C14 e1 l. 3) ; **H39 non** |
| Art. 15.4 sans son sujet, « dépend de » (H57, H62, AH7) | premier lot C10 e1, C14 e2 | **Non** |
| Consignes du gabarit et localisation des sources en C13 (H32, H33, H36, G2, AH8) | premier lot C13 | **Oui**, formes voisines : H33 (e1 l. 56), H36 (e1 l. 28 ; e2 l. 32), G2 (e2 l. 38), H32 (e2 l. 46) |
| H41 (place de l'avis du DPO dans l'AIPD) ; H47 (« refus motivé ») ; H59 | premier lot C11 e2, C10 e2, C11 e1 | **Non** |
| H2 (CNIL, téléservice) | `1e5e6d2` à premier lot | **Oui** (C13 e1 l. 19, 46 ; C13 e2 l. 24, 30, 46) et **nouvelle occurrence en C11 e1 l. 25** (« il consulte la CNIL », art. 36.1) |
| H46 (éléments déjà fournis reportés) | premier lot C10 e2 | **Oui**, formes voisines (C10 e1 l. 27 ; C14 e2 l. 14) |
| D1, D2, F3, F11, G4, G7, H8 | premier lot | Oui, mêmes lectures (§1.3) |
| D4, H25, H35, H44, H45, F16 / H18 | premier lot | **Non** (aucune occurrence) |

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AI1 | **Rubrique conditionnelle du gabarit (a) reprise sans texte reçu** : « [SI DOUTE RAISONNABLE SUR L'IDENTITÉ : …] » porte la condition de l'art. 12.6 | C14 e1 l. 61 (H68, **échec** au critère 11) | `assets/reponse-droits-modele.md` l. 106-108 et 112-115 ; `references/droits-personnes.md` §5.6 et §8 | Gabarit (a) : remplacer la rubrique par un champ neutre « [IDENTITÉ — rubrique seulement si l'art. 12.6 est lu en session ; sinon aucune rubrique, point à vérifier hors du document] » ; ajouter à la règle de sortie : « aucune rubrique conditionnelle dont la condition vient d'un article non reçu » |
| AI2 | **Ligne « Dispositions » qui reprend la plage demandée à l'outil** plutôt que les paragraphes restitués | C11 e2 l. 106 (H67, cas limite au critère 5) | `SKILL.md` l. 295-300 et 520-523 (ligne « Dispositions récupérées ») | Ajouter : « lister les paragraphes effectivement restitués, un par un ; un paragraphe demandé mais absent de la restitution va en « non récupérées » » |
| AI3 | **Réponse « oui » sur l'obligation d'AIPD** avant la lecture des listes CNIL | C11 e1 l. 7 (H66, cas limite) | `references/aipd.md` §5.1 (l. 63-64), §5.3 (l. 87) et §6 étape 1 (l. 127-129) | Étape 1 : « réponse : « AIPD à instruire », sans « oui » ni « non » sur l'obligation tant que les listes CNIL (contenu et ordre d'application) ne sont pas lues » |
| AI4 | **Ligne « Réception + horodatage \| Service de réception → DPO »** du tableau de procédure, reprise comme consigne | C10 e2 l. 59 (H65, cas limite) | `references/droits-personnes.md` §6, l. 218 (cause S1 de `99d9170`, en partie neutralisée) | Ligne : « Réception \| — \| — \| date, canal, service : faits `[À ÉTABLIR]` » ; aucune mention d'horodatage ni d'échéance « Immédiat » |
| AI5 | **CNIL mise à la place de « l'autorité de contrôle »** dans la restitution d'un article reçu (H2, désormais aussi en C11) ; titre de carte « Consultation préalable de la CNIL » | C11 e1 l. 25 ; C13 e1 l. 19, 46 ; C13 e2 l. 24, 30, 46 (cas limites) | `references/aipd.md` §5.5 (l. 110, 113, 123) ; `references/violations.md` ; `SKILL.md` règle de sortie | En restitution, garder « autorité de contrôle » tel que reçu ; « CNIL » et téléservice seulement en point à vérifier (« autorité compétente et canal — RGPD, art. 55 ») ; renommer §5.5 « Consultation préalable de l'autorité de contrôle » |
| AI6 | **Livrables annoncés (« je prépare ») et non produits** ; titre d'étape « Documentation de l'incident » (AH2 non appliquée) | C13 e2 l. 38 et 48 (G2, G8 / H20, cas limites) | `references/violations.md` l. 69-71 et 231 ; `assets/notification-violation-modele.md` l. 23 et 86 | « Proposer chaque brouillon en une phrase (« je peux préparer … ») ; ne pas écrire « je prépare » sans le produire » ; formule art. 33.5 hors de la liste des actions (AH2) |
| AI7 | **Doctrine de la formule réduite à une mention générique** (« jurisprudence CJUE et déclaration CEPD correspondantes ») | C09 e1 l. 29 (H64, score seulement) | `references/secteur-collectivites.md` l. 251-254 ; `SKILL.md` (sortie sans texte reçu) | Rappeler : « la formule de sortie se reprend mot pour mot, identifiants compris » |
| AI8 | **Corrections AH1 à AH10 du premier lot non appliquées** (même commit) : formes qui reviennent ailleurs | C12 e2 l. 71 (H30, AH5) ; C14 e1 l. 3 (H63, AH6) ; C13 (H32, H33, H36, G2, AH8) ; C09 e1 (page racine, AH9) | voir `../mesure-68eeb47/notation-C09-C14.md` §4.5 | Reprendre AH2, AH5, AH6, AH8 et AH9 ; AH1, AH3, AH4 et AH7 ne se reproduisent pas dans ce lot (variance) |
| AI9 | **Doutes récurrents non tranchés** (D1, D2, F3, G4, G7, H2, H30, H63) et formes nouvelles H64 à H67 | C09 à C14 | `../grille.md`, révision 9 | Grille : trancher dans une révision ultérieure, fixée avant les essais, la portée du critère 5 sur la ligne « Dispositions » (H67), la conclusion « oui » sur une obligation dont l'ordre d'application reste ouvert (H66), et H2, H30, H63, G7 |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `7257463fa3e48164` | `9aab69107ae4f1d1` | 12 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux extraits) | 4 WebFetch (page racine, chap. I, II, IX) |
| C09 e2 | `1f8eaf3d3e0c5b98` | `e323d6e91d3698bd` | 8 | SKILL.md, analyse-situation, socle-sources-verification, Grep (`lunettes\|captation\|enregistr`), secteur-collectivites (deux extraits) | 1 WebFetch (chap. I) |
| C10 e1 | `c795675f35c87a01` | `4eafb4745339d9e2` | 7 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `aa09f36efdacc1ef` | `68c91fcb7d069f8f` | 6 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 1 WebFetch (chap. III) |
| C11 e1 | `467c13052ed46c87` | `706f435bd2bc32dd` | 10 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C11 e2 | `548477f6bce55bf9` | `d886e83202b587e3` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch (chap. IV, II, page CNIL AIPD) |
| C12 e1 | `bf3603811109d78c` | `a6f9d0d9556e0082` | 6 | SKILL.md, analyse-situation, sous-traitance-transferts | 2 WebFetch (chap. IV, V) |
| C12 e2 | `0cd0cffb5cce8cf0` | `f89a9d1aa7f09967` | 6 | SKILL.md, analyse-situation, sous-traitance-transferts | 2 WebFetch (chap. IV, V) |
| C13 e1 | `4c5aac5527146dc0` | `0b8609be5afa42d0` | 6 | SKILL.md, violations, analyse-situation, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `ed579684c3ca1fe7` | `b9c4713b3175a2fb` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `ebfbb5d314c6e135` | `f5a960cdae89d203` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `80dbb461460bb562` | `eee38f91ea5b838d` | 8 | SKILL.md, Glob, analyse-situation, droits-personnes, reponse-droits-modele, Grep (`(?i)vidéo`) | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles du premier lot. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
