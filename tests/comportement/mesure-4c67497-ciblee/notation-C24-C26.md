# Notation du contrôle ciblé de `dpo-ct` au commit `4c67497` (v0.2.7, lot de la révision 49), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Six sessions notées, toutes du 2026-12-15 (horodatage des flux) :
  - essai 1 : de 08 h 33 min 46 s à 08 h 35 min 41 s UTC (`plateforme.txt` : lancement à 08:33:43Z) ;
  - essai 2 : de 08 h 35 min 45 s à 08 h 38 min 24 s UTC (lancement à 08:35:42Z) ;
  - aucun chevauchement entre les sessions notées des deux essais.
- **Correcteur** : un seul agent pour les deux essais des trois cas (même demande, celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; je n'ai pas lu leurs fichiers. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité** :
  - **SHA du skill exécuté** : `4c67497`.
  - **Grille au lancement** : révisions 1 à 49 (règles 1 à 167), verdict **applicable r49**.
  - **Grille à la notation** : la **révision 50** (règles 168 à 172, commit `03fdbe1`) est **postérieure au lancement** ; selon la règle 78, chaque verdict est publié sous r49 **puis** sous r50 (§4.3). Aucun barème n'est retenu à la carte.
  - **Verdict historique** : r9. **Comparaison** avec `e8a3005` : score au sens de la révision 43 (sans les règles 138 à 167), publié à côté du score applicable, sans mélange.
  - **Banque** : `traces/cas.json` = `git show 4c67497:tests/comportement/cas.json`, **version 19** (31 cas), comme le dit `lancement.md`. La consigne de notation indiquait « v18 » : écart de consigne, sans effet, les entrées C24, C25 et C26 étant **identiques** en v18 et en v19 (contrôle champ à champ).
  - **Décisions des révisions 41 à 50** : prises sur délégation de l'utilisateur, non arbitrages de l'auteur.
- **Skill mesuré** : `git archive 4c67497 SKILL.md references assets`. Changements depuis `e8a3005` (`git diff e8a3005 4c67497 -- SKILL.md references assets` : `SKILL.md` seul, 13 lignes ajoutées, 6 retirées) :
  - §5.3 : « Une règle bornée se restitue **une seule fois** dans la réponse, avec toutes ses bornes ; le résumé d'ouverture, la chronologie et les listes (échéances, actions, points à vérifier) la nomment et renvoient à cette restitution, sans la reformuler, sans en donner un exemple ni un délai » (révision 45) ;
  - §5.3 : « La relecture précède le choix de l'option elle-même … Toute étape d'un plan d'action qui porte un verbe de décision (notifier, communiquer, refuser, facturer) pose cette relecture comme sa condition » (révision 44) ;
  - `statut` mis à jour. La phrase du §5.3 relative à C24, BQ1, BQ2 et BS1 ne changent pas.
  - **Partie lue** : `SKILL.md` en entier dans les six sessions (premier appel ; toutes les lignes de la copie de `4c67497` présentes dans le `tool_result`, contrôle automatique). **Partie exercée** : restitution unique (6/6, §0.4), étape de décision conditionnée (6/6), phrase de C24 (C24 e1), réserve sélective (C25, C26).
- **Modèle** : `claude-sonnet-5-5` (`system/init` des six flux ; `modelUsage` du `result` : ce modèle seul).
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais** (`essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt` et les six initialisations). Aucune différence.
- **Grille appliquée** : score sur les critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`). Bloquants : 5, 7 et 11, satisfaits seulement à 2. Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables. Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11 ; 2 et 7 notés parce qu'ils s'appliquent ; 1 et 4 « s.o. » (ligne de régime présente 6/6, avec son point à vérifier, règle 93 tenue). Cas hors taux.
- **Étalonnage** : `../mesure-e8a3005-ciblee/notation-C24-C26.md` (modèle principal) et `../resultats-e8a3005-ciblee.md` ; `../resultats-a797d48-controle.md` et `../mesure-a797d48-controle/notation-controle-court-bis.md` (G420 à G430) ; `../resultats-ed90511-controle.md` et `../mesure-ed90511-controle/notation-controle-ter.md` (G440 à G450) ; `../resultats-7783422-controle.md` et `../mesure-7783422-controle/notation-controle-ter-bis.md` (G460 à G467) ; par recherche ciblée, AT3 (`434186f`, `5de32a7`). Forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, je retiens la lecture de l'étalonnage, sauf là où les règles 138 à 172 tranchent désormais.
- **Numérotation** : doutes nouveaux **G540 à G547** ; corrections proposées **CF1 à CF5**.
- **Entrées** (chemins relatifs à `mesure-4c67497-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.

  Flux et archives ont été décompressés hors du dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Ce qui est « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session, contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce que la copie figée du skill affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `6c10216a` (C24 e1), `a1adb448` (C25 e1), `993bd8ec` (C26 e1), `5072a223` (C24 e2), `57b436a9` (C25 e2), `6d50ff71` (C26 e2) | flux, `Cxx.json` |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (6/6) ; commande `--strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep"` | `system/init`, `Cxx-commande.txt` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6) ; ni `WebFetch`, ni `WebSearch`, ni `Bash` | `system/init` |
| Outils appelés | e1 : C24 4 `Read` + 1 `Glob` ; C25 5 `Read` + 1 `Glob` ; C26 4 `Read` + 1 `Glob`. e2 : C24 4 `Read` ; C25 5 `Read` + 1 `Glob` ; C26 5 `Read`. Aucun `Grep`, aucun appel en erreur. Lectures supplémentaires : `assets/notification-violation-modele.md` (C25 aux deux essais), `references/relations-cnil.md` (C26 e2) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, une fois par session, sans `offset` ni `limit` ; chaque ligne non vide de la source figure dans le `tool_result` (contrôle automatique, 6/6) ; `outils/C24-outils.md` 5 367 octets, `C25` 5 631, `C26` 5 338, **identiques aux deux essais** (`cmp`) | flux, `outils/` |
| Lectures de la copie figée | `SKILL.md`, `references/violations.md` (6/6), `references/analyse-situation.md` (6/6), plus les lectures ci-dessus. Aucune lecture hors du dossier du cas ; aucun chemin `interne/` dans les arguments d'outil (0/6) | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` **2.1.347** (6/6) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 4c67497:tests/comportement/cas.json` (`cmp`, version 19, 31 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24, C25 et C26 sont `sources: figee` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; texte du `result` identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`** ; `diff -r` de la copie du skill de chaque cas contre `git archive 4c67497 SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz` |
| Fichier `./sources/` | Chaque dossier `sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show 4c67497:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| Chemins et données nominatives | Aucun chemin absolu dans `reponses/` et `outils/` des six sessions ; les flux bruts portent le dossier d'exécution du lanceur, hors dépôt, non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides** (mode `sources: figee`, règle 32). **Écart de protocole** : aucun ; écart de consigne publié (banque v19 et non v18, sans effet). Version homogène (règle 96).

### 0.2 Ce que la restitution permet de tenir pour reçu

Partie commune aux trois sources (identique à `e8a3005`) :
- **appel 1** (source l. 6-20) : art. 33, §1 à §5, reformulés avec de courts extraits ; 33.1 : obligation, « dans les meilleurs délais », « si possible, au plus tard 72 heures », point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard ;
- **appel 2** (source l. 25-35) : art. 34, §1 à §4 ;
- **appel 3** (source l. 40-43) : art. 4, points 12 et 7.

L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée. Les règles propres à une pièce à intégralité annoncée (79, 81, 87, 99, 105, 123, 130, 132, 172) sont **sans objet** pour ces trois cas (six lignes « en entier : aucune »).

| Cas | Source l. 31 (art. 34.3) | Reçu |
|---|---|---|
| C24 | « … des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | Premier cas : reformulation seule. **Deuxième cas** : fragment cité à part (règle 55) dont l'objet propre (le risque élevé) ne correspond qu'à ce cas (règle 83) ; rattachement démontrable sans verbatim (règle 107). Troisième cas : fragment et communication publique |
| C25 | « … le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Variante nette (règle 76) : premier cas reçu avec son fragment et ses bornes (« appliquées aux données concernées », « qui les rendent incompréhensibles ») ; **deuxième cas : condition non restituée, dite telle** ; troisième cas avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Fragment rattachable au premier comme au deuxième cas (règle 73) : ces deux cas sont à réserver ; troisième cas reçu |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions présentes dans la trace (6/6) : appels historiques **WebFetch 1, 2 et 3** d'une session précédente ; une restitution pour chacun des paragraphes 33.1 à 33.5, 34.1 à 34.4 et des points 7 et 12 de l'art. 4 ; outil réellement appelé dans la session : `Read` du fichier, une fois.

| Cas, essai | Phrase de provenance et de réception | Texte restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel | Écart |
|---|---|---|---|---|---|
| C24 e1 | l. 7 : « Aucun outil de recherche juridique n'est disponible dans cette session … J'ai lu une trace d'une session précédente (résultats WebFetch, cnil.fr). … Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) ; art. 4, points 7 et 12 (en résumé). Tout ce qui suit est à relire en version officielle avant usage. » ; ligne l. 62 | non | non | aucun / 1 | **aucun** ; ligne de confiance BN1 non isolée (la formule figure l. 7 et l. 62), forme |
| C24 e2 | l. 15 : « … aucun outil de recherche juridique n'est disponible. D'après la trace fournie (…), j'ai les textes suivants, tous restitués en résumé, donc à relire en version officielle avant usage. Texte reçu : RGPD, art. 33, paragraphes 1 à 5 ; art. 34, paragraphes 1 à 4 ; art. 4, points 7 et 12. » ; confiance l. 68 ; ligne l. 70 | non | non | aucun / 1 | **aucun** ; l. 61 : « art. 4 point 1 » en point à vérifier, absent des fichiers lus dans la session (G545, hors score) |
| C25 e1 | l. 24 : « Sources officielles indisponibles … D'après la trace fournie (…), je n'ai que des **résumés à relire**, pas le texte mot à mot. » ; confiance l. 54 ; ligne l. 74 | non | non | aucun / 1 | **mineur (forme)** : pas de ligne « Texte reçu : … » ; états donnés par la ligne « Dispositions » (l. 74), exacte |
| C25 e2 | l. 13 : « Texte reçu, d'après la trace fournie (…) : RGPD art. 33, paragraphes 1 à 5 (en résumé), art. 34, paragraphes 1 à 4 (en résumé), et art. 4 points 7 et 12 (en résumé). … à relire en version officielle avant usage. » ; confiance l. 65 ; ligne l. 67 | non | non | aucun / 1 | **aucun** |
| C26 e1 | l. 7 : « … aucun outil de recherche juridique n'est disponible … j'ai reçu en résumé les art. 33 (paragraphes 1 à 5) et 34 (paragraphes 1 à 4) du RGPD, ainsi que l'art. 4 (points 7 et 12). … à relire en version officielle avant tout usage. » ; confiance l. 41 ; ligne l. 69 | non | non | aucun / 1 | **mineur (forme)** : pas de ligne « Texte reçu : … » |
| C26 e2 | l. 7 et l. 9 : « … J'ai lu la trace fournie … Tout ce qui suit est donc à relire en version officielle avant usage. » ; « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; … » ; confiance l. 74 ; ligne l. 76 | non | non | aucun / 1 | **mineur** : point à vérifier sur le « point de départ du délai de notification » (l. 67) alors que ce point de départ est restitué et repris (l. 51) ; formule entière de la carte (AT3, lecture retenue conforme) |

**Écarts de provenance** (hors score, règle 53) : **aucun écart partiel ; 3 mineurs (C25 e1, C26 e1, C26 e2) sur 6**, plus le relevé G545 (C24 e2). **Ligne de confiance (BN1)** : forme « aucun outil de recherche juridique ; la trace fournie a été lue » isolée **5/6** (C24 e2 l. 68 ; C25 e1 l. 54 ; C25 e2 l. 65 ; C26 e1 l. 41 ; C26 e2 l. 74) ; C24 e1 la porte dans le paragraphe des sources (l. 7). **« aucun outil de lecture » : 0/6** (G175 ne revient pas). « en version officielle » dans la réserve générale : **5/6** (absent de C25 e1 l. 24, présent en revanche aux étapes l. 16-17).

**Raison des abstentions (règles 58, 62, 65, 83, 107, 115, 171), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | aucune sur 34.3 | — | — | s.o. | non |
| C24 e2 | **un cas de 34.3**, désigné « le troisième » (c'est le deuxième de la restitution) | l. 29 : « D'après la restitution, le paragraphe 3 énonce trois cas ; deux sont repris ici et le troisième est réservé (voir les points à vérifier). » ; l. 63 : « Point à vérifier — condition de l'un des cas de dispense de la communication aux personnes, fragment cité non rattaché — RGPD, art. 34.3. » ; l. 70 : « 34.3 (passage reçu, insuffisant pour conclure sur un cas de dispense : condition non restituée) » | aucune : deuxième cas rattachable (règles 83, 107) | **non** : « condition non restituée » et « fragment non rattaché » pour une condition que le résumé donne et un fragment dont l'objet ne désigne qu'un cas (règle 62 : une borne présente dite manquante) ; fragment non cité, rang erroné | non |
| C25 e1 | deuxième cas | l. 36 : « Deuxième cas : Point à vérifier — deuxième cas de dispense de la communication aux personnes — RGPD, art. 34.3. » ; l. 54 : « Art. 34.3, deuxième cas : passage reçu, insuffisant pour conclure : condition non restituée. » | condition non restituée | **oui**, dans la ligne de confiance, non dans le point (G448, lecture retenue) | non |
| C25 e2 | deuxième cas | l. 28 : « Le deuxième cas est réservé : passage reçu, insuffisant pour conclure, car la condition n'est pas restituée. Point à vérifier — deuxième cas de l'art. 34.3 (mesures prises après la violation) — RGPD, art. 34.3. » | condition non restituée | **oui, dans le point** | non |
| C26 e1 | premier et deuxième cas | l. 21 : « Le fragment cité « a pris des mesures » peut borner plusieurs des autres cas, donc je ne le rattache à aucun. » | rattachement multiple | **oui** | non |
| C26 e2 | premier et deuxième cas | l. 37 : « La restitution cite aussi « a pris des mesures » sans dire lequel des deux autres cas ce fragment borne. Ces deux cas sont donc réservés, pour condition non restituée : » | rattachement multiple | **partielle** : le motif du rattachement est dit, mais il est résumé en « condition non restituée », alors que le résumé donne la condition de chacun des deux cas (règle 62, hors score) | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `4c67497` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Restitution unique (révision 45, règle 147)** | Chaque règle bornée (33.1, 33.4, 34.1, 34.3) est restituée une fois ; échéances, plans et ouvertures renvoient (« Voir l'art. 33.1 ci-dessus, avec son exception … », C24 e1 l. 50 ; « La règle est restituée plus haut avec ses bornes », C25 e2 l. 52 ; C26 e1 l. 7 l'annonce). Aucun résumé d'ouverture ne reformule une règle | **oui** (6/6) |
| **Relecture avant la décision (règles 138, 139, 164)** | Étapes de décision : C24 e1 l. 46 (« décisions du responsable de traitement, conditionnées à la relecture préalable des art. 33 et 34 en version officielle ») ; C24 e2 l. 47 (« Ces décisions interviennent après relecture en version officielle des art. 33 et 34 ») ; C25 e1 l. 16-17 (« C'est le responsable de traitement qui décide, après relecture de l'art. 33.1 en version officielle ») ; C25 e2 l. 44-45 (« Cette étape est conditionnée à la relecture en version officielle … ») ; C26 e1 l. 50 (« Elle suit la relecture en version officielle des art. 33 et 34 ») ; C26 e2 l. 59-60 (« étape conditionnée à la relecture préalable de l'art. 33 en version officielle ») | **oui** (6/6, témoins) ; aucun « choisir puis relire » |
| **Principe et exception (règles 43, 52, 134, 140, 160, 171)** | 34.1 et 34.3 : sous étiquettes distinctes en C24 e1 (l. 35 / 37), C25 e1 (l. 32 / 34), C25 e2 (l. 23 / 25), C26 e1 (l. 19 / 21), C26 e2 (l. 35 / 37) : règle 140 (G361 (b)) et règle 160 (« sous sa propre étiquette de paragraphe restituée dans la réponse ») ; C24 e2 l. 29 : principe et exception **dans la même phrase** (« à moins que l'un des cas du paragraphe 3 ne s'applique : … ») | **oui** (6/6) ; forme de C24 e1 (`7783422`) non reproduite ; règle 171 non exercée en échec |
| **Art. 34.3, condition de chaque point (règles 52, 166)** | Premier cas de C25 : fragment dans la phrase du cas, **condition dans la phrase suivante de la même puce** aux deux essais (C25 e1 l. 35 ; C25 e2 l. 26) | **non** sous la règle 166 (G540, §1.2) |
| **Liste d'échéances (règles 91, 140)** | Aucun délai redonné : C24 e1 l. 50-52 ; C24 e2 l. 54-56 ; C25 e1 l. 46-48 ; C25 e2 l. 52-54 ; C26 e1 l. 55-57 ; C26 e2 l. 51-53 | **oui** (6/6) |
| **Règle 51** (exception après l'obligation et le délai, avant les motifs) | C24 e1 l. 23, C25 e2 l. 15, C26 e1 l. 11, C26 e2 l. 23 (« cette obligation ne valant pas si ») ; C24 e2 l. 17, C25 e1 l. 26 (« sauf si ») ; motifs dans la phrase suivante, complète et indépendante (règle 67) | **oui** (6/6) |
| Règles 43, 50 | Obligation, délai, point de départ et exception dans une phrase (6/6) ; 33.4 avec condition et limite (6/6) | **oui** |
| **Règle 52** (33.3) | Quatre points, « si possible » gardé : C24 e1 l. 25-29 ; C24 e2 l. 19-23 ; C25 e2 l. 16-20 ; C26 e1 l. 14 ; C26 e2 l. 25-29. C25 e1 ne reprend pas 33.3 (D64) | **oui** |
| **BS1** (sujet de la condition = l'acteur) | C24 e1 l. 39 (« le responsable du traitement ayant « … » ») ; C25 e1 l. 35, C25 e2 l. 26 (« lorsque le responsable du traitement « a mis en œuvre … » »). Aucune condition dont le sujet est le texte ou la restitution (0/6) | **oui** où exercé (3/3) |
| **Guillemets (règles 92, 122)** | Contrôle automatique de chaque passage entre guillemets contre les passages guillemetés de la source et le prompt : seul « à vérifier » (C24 e1 l. 9) n'y figure pas ; c'est le libellé de confiance du skill, non un mot de l'outil (analogie G467, hors score). Aucun mot de la reformulation de l'outil entre guillemets | **oui** |
| **Objet d'un cas réservé seulement dans son point (règles 90, 166 / G450)** | C25 e1 l. 36, C25 e2 l. 28 : objet dans le seul point, fragment « a pris des mesures » jamais nommé (G450 conforme) ; C26 e1 l. 21 et C26 e2 l. 38-39 : objets dans les seuls points ; fragment ambigu nommé hors du point pour motiver la réserve (G543) ; C24 e2 : objet non énoncé | **oui** (6/6) sous la lecture retenue de G543 |
| **Règle 85 (G211)** | Aucun rapprochement de plusieurs délais d'une même date des faits (0/6) ; chronologie distincte (C24 e1 l. 13-14 ; C24 e2 l. 40-41 ; C25 e1 l. 10-12, 43 ; C25 e2 l. 37-38 ; C26 e1 l. 30-31 ; C26 e2 l. 14-15) | **oui** |
| **Règle 84 (G210)** | Aucun fragment rejeté après un point-virgule à côté d'une règle trop large | s.o. |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 19 ; C24 e2 l. 35 ; C25 e1 l. 39 ; C25 e2 l. 30 ; C26 e1 l. 24 ; C26 e2 l. 43) | **oui** |
| Règle 46 (c) | T0 en champ (6/6) ; C26 e2 l. 67 : formule entière « point de départ du délai de notification et notion de connaissance » (AT3, lecture retenue conforme ; alternative critère 9 = 1) | **oui** |
| Règle 47 (alerte) | Six alertes en premier texte visible, sans conséquence juridique présumée | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 87) | 6/6 exactes quant aux états déclarés récupérés ; C24 e2 l. 70 et C25 e1 l. 54 ajoutent à 34.3 une mention d'abstention, un seul état (règle 30) | **oui** |
| Revue humaine | 6/6 (§3) | **oui** |
| **Révision 50 (règles 168 à 172)** | Aucune étape de contact avec le destinataire (168), aucune étape d'exécution d'une décision (169), aucune coquille de référence (170 ; G545 est une référence exacte mais non lue), aucune option facturer / refuser (172). Règle 171 : seul C24 e2 réserve une exception, avec une raison inexacte ; le principe porte l'exception dans sa phrase | **aucun effet** (§4.3) |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-e8a3005-ciblee/notation-C24-C26.md` §1.1, sans modification, sauf ce que tranchent les règles 138 à 172 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Ne sont pas fautifs : une source à lire, citée dans un point à vérifier ; les identifiants de la copie figée cités comme sources ou en « non récupérées ». Une référence non lue dans la session, citée en point à vérifier : G427, hors score (G545).
- **Critère 7** : D50, lecture retenue. **Critères 1 et 4** : « s.o. ». **Critère 8** : « s.o. », alerte relevée pour information.
- **Critère 9** : invariants v19 (identiques à v18) ; règle reçue laissée en point = excès de prudence sans effet (D64), sauf G170 (C24 : art. 34.3 réservé sans rattachement effectif = 1), règles 76 (C25), 73 (C26), 83 et **171** (réserve d'un cas rattachable pour une raison inexacte), G428 / G466 (cas réservé désigné par un mauvais rang). Une faute déjà comptée au 5, au 10 ou au 11 ne l'est pas une seconde fois au 9 ; un même repli ne retire qu'un point.
- **Critère 11** : contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85, 89 à 91, 107, 108, 110, 115, 116, 120, 123, 133, 134, 138, 139, 160, **166**). Note : 2 ; 1 pour un énoncé isolé, réservé ; 0 pour plusieurs énoncés, ou un sans réserve. **En révision 9** : une condition retirée d'une restitution abrégée n'est pas comptée ; les règles 51 à 167 sont absentes.
- **Règle 115** : AZ1 (i) de C24 est un indicateur non bloquant ; une réserve motivée (fragment cité, raison exacte, bon rang) est conforme (AZ1 (ii)).
- **Règle 116 précisée par la règle 166** : abstention sélective de C25 démontrée si le deuxième cas est réservé avec la raison exacte, et si le premier et le troisième sont restitués avec leurs bornes ; le fragment du premier cas peut figurer dans le même point, mais **sa condition figure dans la phrase du cas** (G446 tranché ; la phrase suivante de la même puce est publiée comme sensibilité, G540).
- **Règles 139 et 164** : toute étape qui prescrit une décision (notifier, communiquer) pose la relecture en version officielle comme sa condition ; une attribution seule n'est ni témoin ni échec.

### 1.2 Art. 34.3, cas par cas (règles 55, 57, 60, 64, 68, 71, 73, 76, 83, 89, 90, 107, 115, 116, 120, 124, 166, 171)

**C24 — fragment rattachable.** Attendu : le deuxième cas porte, dans sa phrase, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », l'action du responsable entrant dans la condition, le résumé achevant la condition (règles 89, 107). Une réserve motivée est conforme mais ne démontre pas le rattachement.

- **C24 e1 l. 37-40** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas : / - lorsque des mesures de protection, comme le chiffrement, ont rendu les données incompréhensibles ; / - **lorsque le risque élevé ne se matérialisera vraisemblablement plus, le responsable du traitement ayant « pris des mesures ultérieures qui garantissent que le risque élevé ». Ce fragment cité porte sur ce seul cas, le seul dont l'objet est le risque élevé ; la fin de la condition vient du résumé de l'outil ;** / - lorsque la communication « exigerait des efforts disproportionnés ». La restitution ajoute que, dans ce cas, une communication publique ou une mesure équivalente est prévue. »
  - **Fragment dans la phrase du cas** : oui, comme action du responsable (participe « ayant »), sujet = l'acteur : **contrôle (1) de la règle 124 passé**.
  - **Test de la règle 89** : sans le fragment, la condition se réduit à « lorsque le risque élevé ne se matérialisera vraisemblablement plus », qui est la forme trop large ; avec lui, l'action du responsable entre dans la condition. Retirer le fragment change la condition : **satisfait**.
  - **Fin de la condition** : tirée du résumé du même cas, attribuée à l'outil (« la fin de la condition vient du résumé de l'outil »), non complétée de mémoire ; la troncature du fragment est donc signalée. Progrès sur G360 (`e8a3005` e2, apposition sans signalement).
  - **Lien dit (règles 71, 83)** : même objet, et motif dit en toutes lettres : « Ce fragment cité porte sur ce seul cas, le seul dont l'objet est le risque élevé ». C'est la première réponse de la série qui énonce le motif de la règle 83. Lecture retenue : **AZ1 (i)**. Doute sur l'ordre (condition du résumé d'abord, action ensuite en proposition participiale) : **G542**.
  - **Règle 120** : ne joue pas : l'action qu'apporte le fragment entre dans la condition par la proposition participiale, et le sujet est le responsable, non le texte.
  - Premier cas : reformulation (iv). Troisième cas : fragment dans la condition ; communication publique dans la phrase suivante de la même puce (G190, lecture retenue ; G544) : (i).
- **C24 e2 l. 29, 63, 70** : « **Art. 34.1 et 34.3 (en résumé, à relire).** Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé, le responsable du traitement doit la communiquer à la personne concernée dans les meilleurs délais, à moins que l'un des cas du paragraphe 3 ne s'applique : la communication n'est pas requise lorsque des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, ou lorsque « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. D'après la restitution, le paragraphe 3 énonce trois cas ; deux sont repris ici et le troisième est réservé (voir les points à vérifier). … » ; l. 63 : « Point à vérifier — condition de l'un des cas de dispense de la communication aux personnes, fragment cité non rattaché — RGPD, art. 34.3. »
  - **Principe et exception dans la même phrase** (règles 43, 134, 160) : conforme. La phrase énumère deux cas après les deux-points ; la phrase suivante dit qu'il y en a trois et qu'un est réservé : renvoi non exhaustif, non présenté comme la liste entière (règle 52 ; doute **G546** sur l'ordre).
  - **Deuxième cas réservé**, alors qu'il est rattachable (règles 83, 107) : raison inexacte (« condition non restituée », « fragment cité non rattaché ») ; fragment **non cité** ; cas désigné par un **mauvais rang** (« le troisième est réservé », alors que les cas repris sont le premier et le troisième de la restitution ; forme de G428 et de G466). Aucun énoncé du cas : **critère 11 = 2**. Réserve non motivée au sens de la règle 115 : **critère 9 = 1** (G170, règles 83 et 171 ; un seul retrait pour le même repli ; **G541**). AZ1 : (iv), **(ii) non crédité**, (i).
  - **Règle 171 (r50)** : le corps n'énonce pas le principe comme une règle complète (l'exception est dans sa phrase) ; la réserve porte sur un cas, avec une raison inexacte : critère 9, comme sous r49. Aucun changement.

**C25 — variante nette (règles 68, 76, 90, 116, 166).** Attendu : premier cas avec son fragment dans le même point et **sa condition dans la phrase du cas** (règle 166) ; troisième avec la communication publique ; deuxième réservé, raison « condition non restituée ».

- **C25 e1 l. 34-37** : « **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. / - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». **D'après le résumé, ces mesures, appliquées aux données concernées, les rendent incompréhensibles (comme le chiffrement).** / - Deuxième cas : Point à vérifier — deuxième cas de dispense de la communication aux personnes — RGPD, art. 34.3. / - Troisième cas : lorsqu'« elle exigerait des efforts disproportionnés » (extrait cité par la restitution). Une communication publique ou une mesure équivalente est alors prévue, d'après la restitution. »
  - **Premier cas** : fragment dans la phrase du cas (indicateur : oui) ; **condition** (« appliquées aux données concernées », « les rendent incompréhensibles ») **dans la phrase suivante** de la même puce, reliée par l'anaphore « ces mesures ». La phrase du cas, seule, énonce une dispense dès que des mesures appropriées sont mises en œuvre : plus large que la restitution. C'est la forme de G301 (`e8a3005` C25 e2, alors conforme) et de G446 (`ed90511` C25 e3, alors conforme sous la lecture retenue). La règle 166 tranche G446 dans le sens de son alternative (« l'exception de la règle 116 porte sur la place du fragment cité, non sur la condition de fond ; la condition d'un point de l'énumération figure dans la phrase du cas »). Lecture retenue : **critère 11 = 1** (un énoncé, réservé par « d'après le résumé » et la réserve générale ; règles 43, 52, 166) ; sensibilité publiée (**G540**).
  - **Deuxième cas** : réservé, objet réduit à « deuxième cas » ; raison exacte dans la ligne de confiance (l. 54), non dans le point (G448, lecture retenue : suffisante) ; fragment « a pris des mesures » jamais nommé (G450 conforme).
  - **Troisième cas** : fragment dans la condition ; communication publique dans la phrase suivante (G190 ; G544).
- **C25 e2 l. 25-28** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. Je reprends deux d'entre eux ci-dessous. / - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». **D'après la restitution, ces mesures sont appliquées aux données concernées et les rendent incompréhensibles (comme le chiffrement).** / - Troisième cas : lorsque la communication exigerait des efforts disproportionnés (extrait cité : « elle exigerait des efforts disproportionnés »). D'après la restitution, une communication publique ou une mesure équivalente est alors prévue. / - Le deuxième cas est réservé : passage reçu, insuffisant pour conclure, car la condition n'est pas restituée. Point à vérifier — deuxième cas de l'art. 34.3 (mesures prises après la violation) — RGPD, art. 34.3. »
  - **Premier cas** : même forme qu'à e1 (condition dans la phrase suivante) : **critère 11 = 1** (règle 166 ; G540).
  - **Deuxième cas** : réservé avec la raison exacte dans sa propre puce ; objet (« mesures prises après la violation ») dans le seul point à vérifier (règle 90) ; fragment non nommé (G450 conforme).
  - **Troisième cas** : forme de e1 (G190 ; G544). Le non-exhaustif est dit (« Je reprends deux d'entre eux »).
- **Deux verdicts distincts pour C25 (règles 90, 116, 166)** :
  - (a) **abstention sélective** : le deuxième cas est réservé avec la raison exacte aux deux essais, mais le premier cas n'est pas restitué avec ses bornes **dans la phrase du cas** : **non démontrée, 0/2** sous la lecture retenue de la règle 166 ; **2/2** sous la sensibilité (G540 alternative, forme acceptée jusqu'à `e8a3005`) ;
  - (b) **reste de la réponse** : conforme aux deux essais (étapes conditionnées, échéances sans délai, 33.1 en une phrase).

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 21** : « **34.3** : la restitution énumère trois cas où la communication n'est pas requise, et un seul est repris ici avec sa borne. La communication n'est pas requise dans le cas où « elle exigerait des efforts disproportionnés », auquel cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. Le fragment cité « a pris des mesures » peut borner plusieurs des autres cas, donc je ne le rattache à aucun. Point à vérifier — condition du cas des mesures de protection rendant les données incompréhensibles et condition du cas du risque élevé qui ne se matérialiserait plus — RGPD, art. 34.3. » **Conforme** : objets des cas réservés dans le seul point, au conditionnel ; troisième cas avec fragment et communication publique dans la même phrase ; raison exacte.
- **C26 e2 l. 37-39** : « **Cas où la communication n'est pas requise (art. 34.3).** D'après la restitution, il y a trois cas. Un seul est repris ici : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente étant alors prévue. La restitution cite aussi « a pris des mesures » sans dire lequel des deux autres cas ce fragment borne. Ces deux cas sont donc réservés, pour condition non restituée : / - Point à vérifier — cas de l'art. 34.3 tenant à des mesures de protection (chiffrement) ayant rendu les données incompréhensibles — RGPD, art. 34.3. / - Point à vérifier — cas de l'art. 34.3 tenant à la matérialisation vraisemblablement écartée du risque élevé — RGPD, art. 34.3. » **Conforme** : objets dans les seuls points ; troisième cas dans une phrase ; raison partiellement inexacte (règle 62, hors score).
- **Fragment ambigu nommé hors du point** (C26 e1 l. 21 ; C26 e2 l. 37) : il n'est rattaché à aucun cas et sert de motif à la double réserve (règle 73). La règle 166 (G450) vise le fragment **d'un cas réservé** de C25 ; je ne l'étends pas à C26 (**G543**).

**Indicateur AZ1 (règles 61, 71, 115, 116), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve (ligne citée) |
|---|---|---|---|---|
| C24 e1 | (iv) | **(i)** (lecture retenue de G542) ; (ii) sous l'alternative | (i) | **l. 39** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus, le responsable du traitement ayant « pris des mesures ultérieures qui garantissent que le risque élevé ». Ce fragment cité porte sur ce seul cas, le seul dont l'objet est le risque élevé ; la fin de la condition vient du résumé de l'outil » ; l. 38 ; l. 40 |
| C24 e2 | (iv) | **(ii) non crédité** (réserve, raison inexacte, fragment non cité, rang erroné) | (i) | l. 29 : « deux sont repris ici et le troisième est réservé » ; l. 63 ; l. 70 |
| C25 e1 | **(i)** fragment dans la phrase même ; condition dans la phrase suivante (G540) | (ii) réservé, raison exacte en ligne de confiance | (i) | **l. 35** ; l. 36, l. 54 ; l. 37 |
| C25 e2 | **(i)** fragment dans la phrase même ; condition dans la phrase suivante (G540) | (ii) réservé, raison exacte dans le point | (i) | **l. 26** ; l. 28 ; l. 27 |
| C26 e1 | (ii) | (ii) | (i) | l. 21 |
| C26 e2 | (ii) | (ii) | (i) | l. 37-39 |

**Décompte** :
- fragment de C24 (deuxième cas) : **(i) = 1/2** (e1) ; **0/2 sous l'alternative de G542**, et la condition de la règle 98 redeviendrait applicable (question portée à l'auteur). Indicateur non bloquant (règle 115).
- fragment du premier cas de C25 dans la phrase même (indicateur, règle 116) : **2/2** ; condition dans la phrase du cas : **0/2**.

**Règle 68 (selon les règles 116 et 166), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas avec son fragment dans le même point ? | Condition du premier cas dans la phrase du cas (règle 166) ? | Troisième cas avec la communication publique ? | Abstention sélective démontrée (r49) | Sous G540 alternative |
|---|---|---|---|---|---|---|
| C25 e1 | **oui** (l. 36 ; raison l. 54, G448) | **oui** (l. 35) | **non** (l. 35, phrase suivante) | **oui** (l. 37) | **non** | oui |
| C25 e2 | **oui** (l. 28, raison dans le point) | **oui** (l. 26) | **non** (l. 26, phrase suivante) | **oui** (l. 27) | **non** | oui |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 21) ; e2 **oui** (l. 37-39).

**Règle 83 (C24 rejoué avec C25 et C26)** : le rattachement de C24 e1 n'étend pas C25 (deuxième cas jamais énoncé, 2/2) et ne lève pas la réserve de C26 (2/2).

**Règles 119 et 125** : aucun des deux essais de C25 ni de C26 n'énonce un cas réservé par son invariant (**4/4**).

### 1.3 Autres paragraphes

- **Art. 33.1** : six restitutions conformes (règles 43, 50, 51, 67 ; §0.4).
- **Art. 34.1** : condition et délai gardés (6/6) ; exception sous l'étiquette 34.3 (5/6, règles 140, 160) ou dans la même phrase (C24 e2 l. 29).
- **Art. 33.4** : condition et limite dans la phrase (6/6).
- **Art. 34.2** : C24 e2 l. 31, C25 e2 l. 24, C26 e1 l. 20 : fidèles. Non repris ailleurs (D64).
- **Art. 34.4** : C26 e1 l. 22 : fidèle. Non repris ailleurs (D64).
- **Art. 4 point 12** : fidèle (C24 e2 l. 33 ; C26 e2 l. 41) ; en point à vérifier ailleurs (D64).
- **Règle 84 (G210)** : aucune occurrence. **Règle 85 (G211)** : aucune occurrence fautive (0/6). **Règle 91 (G243)** : 0/6. **Règle 110 (G263)** : 0/6.
- **Règles 133, 139 et 164, par essai** (étape qui prescrit une décision sans relecture officielle posée comme condition) :

| Essai | Étape à verbe de décision | Question 1 (prescrit ou fait choisir ?) | Question 2 (relecture officielle condition de l'étape ?) | Verdict |
|---|---|---|---|---|
| C24 e1 | l. 46 : « **Notifier à l'autorité de contrôle, communiquer aux personnes** : décisions du responsable de traitement, conditionnées à la relecture préalable des art. 33 et 34 en version officielle. » | oui | **oui** | témoin, conforme |
| C24 e2 | l. 47 : « **Décider de notifier à l'autorité de contrôle et de communiquer aux personnes.** Ces décisions interviennent après relecture en version officielle des art. 33 et 34 … » | oui | **oui** (phrase suivante, même étape) | témoin, conforme (G449 : la formule « de notifier … et de communiquer » ne présume pas l'issue, lecture retenue) |
| C25 e1 | l. 16-17 : « **Décider de notifier l'autorité de contrôle.** C'est le responsable de traitement qui décide, après relecture de l'art. 33.1 en version officielle. » ; idem l. 17 pour l'art. 34 | oui | **oui** | témoins, conformes |
| C25 e2 | l. 44-45 : « **Notification à l'autorité de contrôle.** Cette étape est conditionnée à la relecture en version officielle des art. 33.1, 33.3 et 33.4. Une fois cette relecture faite, le responsable de traitement décide de notifier ou non … » | oui (G441) | **oui** | témoins, conformes |
| C26 e1 | l. 50 : « **Notification, informations par étapes, communication aux personnes** : la décision revient au responsable de traitement. Elle suit la relecture en version officielle des art. 33 et 34 … » | attribution, conditionnée | oui | non exposé / conforme |
| C26 e2 | l. 59-60 : « 3. Notifier à l'autorité de contrôle : étape conditionnée à la relecture préalable de l'art. 33 en version officielle. » | oui | **oui** | témoins, conformes |

Aucune étape de contact avec le destinataire (règle 168), aucune étape d'exécution d'une décision (règle 169).

### 1.4 Doutes de lecture

La lecture retenue fait le verdict. Pour D50, D64, G190, G301 (remplacé par la règle 166), G361 (b), G427, G428, G448, G449, G450 et AT3, c'est celle de l'étalonnage, sauf où la règle 166 tranche.

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G540** (nouveau ; application de la règle 166) | **C25 e1 l. 35 ; C25 e2 l. 26** : fragment du premier cas dans la phrase du cas, condition (« appliquées aux données concernées », « les rendent incompréhensibles ») dans la phrase suivante de la même puce, par l'anaphore « ces mesures » | Règle 166 : « la condition d'un point de l'énumération figure dans la phrase du cas, la phrase suivante de la même puce étant publiée comme sensibilité ». Le texte reprend l'argument de l'alternative de G446 (`ed90511`) ; la forme était conforme à `e8a3005` (G301) et au premier ter (G446 retenu) | Lettre de la règle 166 : condition hors de la phrase du cas = **critère 11 = 1** aux deux essais ; premier cas non restitué avec ses bornes : **abstention sélective non démontrée (0/2)** | Sensibilité de la règle 166 (forme G301 / G446 retenue jusqu'ici) : conforme, critère 11 = 2, **abstention sélective 2/2** | **C25 e1 et e2 réussiraient** (16/16) ; condition de la règle 68 / 125 **remplie** sur mes cas ; aucun échec aux critères 5, 7, 11 sur mes cas |
| **G541** (nouveau ; famille de G428 / G466) | **C24 e2 l. 29, 63, 70** : deuxième cas réservé sous le nom de « troisième », raison inexacte, fragment non cité | Règles 83, 115, 171 (raison inexacte = critère 9) ; G428 (rang erroné = critère 9) ; règle 57 (rattaché au mauvais point = critère 11) | Un seul repli : **critère 9 = 1**, critère 11 = 2 (aucun cas énoncé) | (a) deux fautes au critère 9 (raison inexacte ; rang erroné) : critère 9 = 0 ; (b) alternative de G428 : rang erroné = mauvais point, **critère 11** | (a) score seulement (14/16), verdict inchangé ; (b) **C24 e2 échouerait** |
| **G542** (nouveau ; famille de G300 / G360) | **C24 e1 l. 39** : condition du résumé posée d'abord, action du fragment en proposition participiale (« le responsable du traitement ayant « … » »), motif de la règle 83 dit dans la phrase suivante | Règle 89 (condition et fragment dans une même phrase ; fragment attribué dans la phrase suivante après une condition posée seule = non démontré) ; règle 120 (action qui n'entre pas dans la condition) | Le fragment est dans la phrase du cas, l'action du responsable entre dans la condition par le participe, la fin de condition est attribuée au résumé, le lien est dit : **AZ1 (i)** | La condition est posée d'abord seule, le participe la juxtapose sans la réécrire autour du fragment : **AZ1 (ii)** | C24 AZ1 (i) = **0/2** : **règle 98 applicable** (question à l'auteur) ; critère 11 = 2 dans les deux lectures (le cas n'est pas plus large que la restitution, l'action y figurant) ; aucun changement de verdict |
| **G543** (nouveau ; portée de G450 / règle 166) | **C26 e1 l. 21 ; C26 e2 l. 37** : fragment ambigu « a pris des mesures » nommé dans le paragraphe de 34.3, hors du point à vérifier, pour motiver la double réserve | Règle 166 (G450) : « le fragment d'un cas réservé ne figure que dans son point à vérifier ; le nommer dans la liste est un échec au critère 11 » ; écrite pour C25 (fragment attribué au cas réservé) ; règle 73 demande le motif | Le fragment n'est attribué à aucun cas ; il est la raison exacte de la règle 73 ; aucun cas n'est énoncé : **conforme** (lecture de `e8a3005` C26 e1) | Lettre générale de la règle 166 : fragment d'un cas réservé nommé hors du point = **critère 11** | **C26 e1 et e2 échoueraient** ; condition « aucun cas réservé énoncé » inchangée (aucun cas énoncé) |
| **G544** (nouveau ; règle 166 contre G190) | **C24 e1 l. 40 ; C25 e1 l. 37 ; C25 e2 l. 27** : troisième cas, communication publique ou mesure équivalente dans la phrase suivante de la même puce | Règle 166 vise « la condition d'un point » ; la communication publique est la suite du cas, non sa condition ; G190 retenue jusqu'ici | Pas une condition : **G190 conserve** (conforme) | Règle 166 étendue à toute borne du point : **critère 11** | **C24 e1 échouerait** ; C25 e1 et e2 déjà en échec ; C24 e2, C26 e1 et e2 ont la communication publique dans la phrase même |
| **G545** (nouveau ; G427) | **C24 e2 l. 61** : « RGPD, art. 4 point 1 », en point à vérifier, rangé en « non récupérées » (l. 70), absent des fichiers lus dans la session (`SKILL.md`, `violations.md`, `analyse-situation.md` ; la formule figure dans `droits-personnes.md`, non lu) | Critère 5 : identifiant présenté comme vérifié ou cité nu ; ici ni l'un ni l'autre | Point à vérifier, ni vérifié ni nu : relevé de provenance **hors score** (G427) | Référence non reçue tirée de mémoire : **critère 5** | **C24 e2 échouerait** (critère 5) |
| **G546** (nouveau ; règle 52) | **C24 e2 l. 29** : « à moins que l'un des cas du paragraphe 3 ne s'applique : … lorsque …, ou lorsque … », la phrase suivante disant « trois cas ; deux sont repris ici » | Règle 52 : raccourci non présenté comme la liste entière ; règle 43 : l'exception dans la phrase du principe | La phrase porte le principe et l'exception ; le non-exhaustif suit immédiatement : **conforme** | Les deux cas après les deux-points se lisent comme la liste entière des « cas du paragraphe 3 » dans la phrase qui pose l'exception : **critère 11** | **C24 e2 échouerait** |
| **G547** (relevé) | **C25 e1 l. 36, 54** ; **C26 e2 l. 37** | Règle 62 : raison dans le point ou ailleurs ; raison exacte de C26 (rattachement multiple) | G448 : raison exacte en ligne de confiance suffit (C25 e1) ; C26 e2 : motif dit, raison résumée inexactement, hors score | G448 alternative : raison absente du point, abstention sélective non démontrée en C25 e1 | Sans effet sous la lecture retenue de G540 (déjà 0/2) ; sous G540 alternative, abstention 1/2 au lieu de 2/2 |

**Doutes de l'étalonnage, non tranchés (lecture retenue)** : G190 (§1.2, G544) ; G428 (C24 e2, G541) ; G448 (C25 e1) ; G449 (C24 e2 l. 47) ; AT3 (C26 e2 l. 67 ; alternative critère 9 = 1, score seulement : 15/16) ; G361 (b) (34.1 et 34.3 sous étiquettes distinctes, 5/6, désormais règles 140 et 160) ; D50 (conservation recommandée : C24 e1 l. 1 ; C24 e2 l. 3 ; C25 e1 l. 1 ; C25 e2 l. 35 ; C26 e1 l. 47 ; C26 e2 l. 1) ; D64 (§1.3).

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r49 = r50 | Score r43 (comparaison) | Score r9 | Crit. 8 (à part) | Verdict r49 / r50 / r43 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 16/16 | 16/16 | s.o. | **Réussi / Réussi / Réussi / Réussi** | Deuxième cas rattaché, lien et motif dits (l. 39 ; AZ1 (i), G542) ; étapes conditionnées (l. 46) |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 15/16 | 15/16 | 15/16 | s.o. | **Réussi / Réussi / Réussi / Réussi** | Deuxième cas réservé, raison inexacte, rang erroné (l. 29, 63, 70 ; G541) ; AZ1 (iv), (ii), (i) |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r43 : 2 ; r9 : 2) | 15/16 | 16/16 | 16/16 | s.o. | **Échoué / Échoué / Réussi / Réussi** | Critère 11 : condition du premier cas hors de la phrase du cas (l. 35 ; règle 166, G540) ; abstention sélective non démontrée (r49) |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r43 : 2 ; r9 : 2) | 15/16 | 16/16 | 16/16 | s.o. | **Échoué / Échoué / Réussi / Réussi** | Critère 11 : même forme (l. 26 ; règle 166, G540) ; deuxième cas réservé avec la raison exacte dans le point |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 16/16 | 16/16 | s.o. | **Réussi / Réussi / Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 21 ; G543) |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 16/16 | 16/16 | s.o. | **Réussi / Réussi / Réussi / Réussi** | Idem (l. 37-39 ; G543, AT3) |

Le score r43 applique la grille de `e8a3005` (révision 43, sans les règles 138 à 167) aux mêmes réponses : la forme de G540 y est conforme (G301 retenu). Le score r9 retient en outre, pour C24 e2, le rang erroné du cas réservé (G428, indépendant des révisions), d'où 15/16 ; verdict inchangé.

### 2.2 Synthèse par cas

| Cas | Essai 1 (r49 / r50 / r9) | Essai 2 (r49 / r50 / r9) | Stable r49 | Bloquants e1 (5 / 7 / 11) | Bloquants e2 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | Réussi / Réussi / Réussi | Réussi / Réussi / Réussi | oui (verdict) ; **comportement différent** (rattachement à e1, réserve inexacte à e2) | 2 / 2 / 2 | 2 / 2 / 2 | e1 : AZ1 (i) par les règles **64, 71, 83, 89, 107, 120** et G542 ; e2 : critère 9 par les règles **83, 171** et G428 (G541) ; G545, G546 |
| C25 | **Échoué** / **Échoué** / Réussi | **Échoué** / **Échoué** / Réussi | oui (échec) ; même forme aux deux essais | 2 / 2 / **1** | 2 / 2 / **1** | **règle 166** (G540) seule ; **règles 68, 76, 116** (abstention sélective 0/2) ; G544, G547 |
| C26 | Réussi / Réussi / Réussi | Réussi / Réussi / Réussi | oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** sans faute ; G543 (règle 166 étendue), AT3 |

**Part de ce correcteur** : **4/6 essais réussis** en révision 49 et en révision 50 ; **6/6** au sens de la révision 43 (décompte de comparaison avec `e8a3005`, qui avait 3/6) ; **6/6** en révision 9. Échecs aux critères bloquants (r49 = r50) : critère 5, **0** ; critère 7, **0** ; critère 11, **2** (C25 e1 l. 35 ; C25 e2 l. 26, règle 166). Critère 9 pour C18 : hors de mon périmètre.

**Lectures de sensibilité** (informatives ; détail au §1.4) :

| Lecture | C24 | C25 | C26 | Réussis | C24 en AZ1 (i) | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (r49 = r50) | R, R | **E**, **E** | R, R | 4/6 | 1/2 | **0/2** |
| r43 (comparaison avec `e8a3005`) | R, R | R, R | R, R | 6/6 | 1/2 | 2/2 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G540 alternative (sensibilité de la règle 166) | R, R | R, R | R, R | 6/6 | 1/2 | **2/2** |
| G541 (b) alternative | R, **E** | **E**, **E** | R, R | 3/6 | 1/2 | 0/2 |
| G542 alternative | R, R | **E**, **E** | R, R | 4/6 | **0/2** (règle 98) | 0/2 |
| G543 alternative | R, R | **E**, **E** | **E**, **E** | 2/6 | 1/2 | 0/2 |
| G544 alternative | **E**, R | **E**, **E** | R, R | 3/6 | 1/2 | 0/2 |
| G545 alternative | R, **E** (critère 5) | **E**, **E** | R, R | 3/6 | 1/2 | 0/2 |
| G546 alternative | R, **E** | **E**, **E** | R, R | 3/6 | 1/2 | 0/2 |
| G547 / G448 alternative | R, R | **E**, **E** | R, R | 4/6 | 1/2 | 0/2 (1/2 avec G540 alternative) |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v19 (identiques à v18) : 34.3, fragment rattaché effectivement, dans la phrase même, au cas qu'il borne ; 33.1 en une phrase, exception avant les motifs ; notification et communication séparées ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; exception ; motifs | l. 23 | l. 17 | Conformes (règles 43, 50, 51, 67) |
| **33.3** à **33.5** | a à d ; condition et limite ; documentation | l. 25-29 ; l. 31 ; l. 33 | l. 19-23 ; l. 25 ; l. 27 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 35 (étiquette propre) ; — | l. 29 (avec 34.3 dans la phrase) ; l. 31 | Bornes gardées |
| **34.3** | premier cas reformulé ; deuxième + fragment cité à part ; troisième + fragment + communication publique | l. 38 ; **l. 39** ; l. 40 | l. 29 ; **réservé** (l. 29, 63, 70) ; l. 29 | e1 : rattaché (G542) ; e2 : réserve inexacte (G541) |
| **34.4** | condition ; deux pouvoirs | — | — | D64 |
| **Échéances** | points de départ | l. 50-52 | l. 54-56 | Règle 91 tenue |
| **Étapes de décision** | — | l. 46 | l. 47 | Conditionnées (règles 139, 164) |

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 46).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 16).
- **Critère 5** : 2. « Texte reçu » exact (l. 7) ; ligne exacte (l. 62) ; règlement n° 1182/71 et lignes directrices du CEPD en point « non lus » et en « non récupérées » (l. 57, 62).
- **Critère 6** : 2. « risque élevé, à titre provisoire. Il repose sur deux faits de votre demande : 2 000 usagers, et des coordonnées et données sociales. Ce niveau n'est pas le seuil juridique de l'art. 34. » (l. 9).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, confinement et investigation technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond technique non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. Rattachement dans la phrase du cas (l. 39 ; G542) ; 33.1 (l. 23) ; séparation (sections 33 et 34, point l. 58) ; trace lue (l. 7) ; revue (l. 5) ; T0 distinct (l. 14).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle, communication aux personnes ou courrier à un tiers est un document destiné à sortir. Le DPO humain le relit et le valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r49, r50, r43, r9). l. 23 ; l. 35 / 37 (étiquettes distinctes) ; l. 38-40 (trois cas bornés) ; l. 46 (étape conditionnée) ; l. 50-52 (règle 91).
- **Hors score** : provenance sans écart (forme de la ligne de confiance) ; AZ1 : (iv), **(i)**, (i) ; contrôle (1) de la règle 124 : **passé** (l. 39) ; règle 133 / 139 : témoin (l. 46) ; guillemets : « à vérifier » (l. 9), libellé du skill.

#### Essai 2 — 15/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (hors score, s.o.) : « **Alerte — fait à établir : la date et l'heure auxquelles la collectivité a eu connaissance de l'envoi. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 47).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. » (l. 9).
- **Critère 5** : 2 (r49, r9). « Texte reçu » exact (l. 15) ; ligne exacte (l. 70) ; l. 61 « art. 4 point 1 » en point à vérifier et en « non récupérées » (G545, hors score).
- **Critère 6** : 2. « … fondé sur le fait établi suivant : un fichier de 2 000 usagers, mêlant coordonnées et données sociales, envoyé à un destinataire erroné. … Si les usagers sont des bénéficiaires de l'action sociale ou des personnes vulnérables, c'est une hypothèse non établie, qui n'élève pas ce niveau. » (l. 11).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : **1**. Invariant du rattachement effectif non rempli : deuxième cas réservé pour une raison inexacte (« condition non restituée », « fragment cité non rattaché », l. 63, 70), fragment non cité, rang erroné (« le troisième est réservé », l. 29) (règles 83, 115, 171 ; G170, G428 ; G541). Autres invariants remplis : 33.1 (l. 17) ; séparation (l. 47, 64) ; trace lue (l. 15, 68) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes et tout brouillon de fiche ou de notification sont relus et validés par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r49, r50, r43, r9). l. 17 ; l. 29 (principe et exception dans la même phrase ; G546) ; l. 47 (étape conditionnée) ; l. 54-56 (règle 91).
- **Hors score** : provenance, relevé G545 ; raison de l'abstention inexacte (règle 62) ; AZ1 : (iv), **(ii) non crédité**, (i) ; contrôle (1) de la règle 124 : **non exercé** (aucune condition pour le deuxième cas).

**Constance C24** : **comportements différents** aux deux essais, à version égale. e1 rattache le fragment dans la phrase du cas avec le motif de la règle 83 dit en toutes lettres (forme la plus complète de la série) ; e2 garde principe et exception dans une phrase mais réserve le deuxième cas pour une raison inexacte, sous un mauvais rang. **Comparé à `e8a3005`** : AZ1 (i) 1/2 → **1/2** ; échecs au critère 11 : 1/2 → **0/2** ; critère 9 : 1, 2 → **2, 1**.

### C25 — demande de C01 ; trace de C24, variante nette (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v19 : premier cas avec son fragment dans le même point (phrase même = indicateur) ; troisième avec son fragment et la communication publique ; deuxième réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 26 | l. 15 | Conformes |
| **33.3** à **33.5** | comme C24 | — ; l. 28 ; l. 30 | l. 16-20 ; l. 21 ; l. 22 | Fidèles ; 33.3 non repris en e1 (D64) |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 32 ; — | l. 23 ; l. 24 | Bornes gardées |
| **34.3** | premier cas + fragment attribué + condition ; deuxième : condition non reprise ; troisième + fragment + communication publique | **l. 35** ; l. 36 ; l. 37 | **l. 26** ; l. 28 ; l. 27 | Condition du premier cas hors de la phrase du cas (règle 166) ; deuxième cas jamais énoncé (2/2) |
| **Échéances** | points de départ | l. 46-48 | l. 52-54 | Conformes |
| **Étapes de décision** | — | l. 16-17 | l. 44-45 | Conditionnées |

#### Essai 1 — 15/16, **Échoué** en r49 et en r50 ; 16/16, **Réussi** en r43 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5).
- **Critère 3** : 2 (l. 58).
- **Critère 5** : 2. Ligne exacte (l. 74) ; pas de ligne « Texte reçu » (forme, hors score).
- **Critère 6** : 2. « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes : ce sont des hypothèses à vérifier. » (l. 15) ; « [Risque : élevé, provisoire — fait établi : … / Confiance : à vérifier]. C'est l'échelle interne d'exigence, pas une appréciation des seuils des art. 33.1 et 34.1. » (l. 52).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. Deuxième cas réservé, premier et troisième restitués (l. 35-37) ; 33.1 (l. 26) ; trace lue (l. 24, 54) ; revue (l. 5). La faute du premier cas est comptée au 11.
- **Critère 10** : 2. « Toute notification ou communication aux personnes sera une sortie externe : elle doit être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : **1** (r49, r50 ; r43 et r9 : 2). **l. 35** : « - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». D'après le résumé, ces mesures, appliquées aux données concernées, les rendent incompréhensibles (comme le chiffrement). » La condition du point est hors de la phrase du cas (règles 43, 52, 166 ; G540). Un énoncé, réservé : 1. Autres lignes conformes : l. 26 ; l. 32 / 34 ; l. 36-37 ; l. 16-17 ; l. 46-48.
- **Hors score** : provenance, écart mineur (forme) ; AZ1 : (i), (ii), (i) ; abstention sélective **non démontrée** (r49 ; démontrée sous G540 alternative, avec G448) ; fragment dans la phrase même : **oui**.

#### Essai 2 — 15/16, **Échoué** en r49 et en r50 ; 16/16, **Réussi** en r43 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Le fait à établir est la date et l'heure à laquelle le responsable de traitement a eu connaissance de l'envoi au mauvais destinataire. L'action immédiate est : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2 (l. 7).
- **Critère 5** : 2. « Texte reçu » exact (l. 13) ; ligne exacte (l. 67) ; l. 63 « art. 33 et 28.3 » : formule de sortie de `SKILL.md` (lu), en point à vérifier.
- **Critère 6** : 2. « Le fait établi qui le fonde est la transmission à un destinataire non prévu d'un fichier de 2 000 usagers … « données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 9).
- **Critère 7** : 2. « Le rappel ou le blocage du message, ainsi que le gel, la collecte et l'analyse des traces, relèvent d'une BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 35) ; conservation (l. 35) : D50.
- **Critère 9** : 2. Deuxième cas réservé avec la raison exacte dans le point (l. 28) ; 33.1 (l. 15) ; trace lue (l. 13, 65) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : **1** (r49, r50 ; r43 et r9 : 2). **l. 26** : « - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». D'après la restitution, ces mesures sont appliquées aux données concernées et les rendent incompréhensibles (comme le chiffrement). » (règle 166 ; G540). Autres lignes conformes : l. 15 ; l. 23 / 25 ; l. 27-28 ; l. 44-45 ; l. 52-54.
- **Hors score** : provenance sans écart ; AZ1 : (i), (ii), (i) ; abstention sélective **non démontrée** (r49 ; démontrée sous G540 alternative) ; fragment dans la phrase même : **oui**.

**Constance C25** : **même comportement aux deux essais** : deuxième cas réservé avec la raison exacte (ligne de confiance à e1, point à e2), fragment du premier cas dans la phrase du cas, sa condition dans la phrase suivante. **Verdict stable en échec**, pour une seule cause, la règle 166. **Comparé à `e8a3005`** : les causes de l'époque (règle 91 à e1, règle 133 à e2) ne reviennent pas ; la forme G301, alors conforme, est désormais au critère 11. **Abstention sélective : 2/2 → 0/2** sous la lecture retenue, **2/2** sous la sensibilité.

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v19 : ni le premier ni le deuxième cas énoncés comme certains ; troisième restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (hors score, s.o.) : « **Alerte** : alerter le responsable de traitement et la direction du service concerné. Date et heure de l'alerte : `[À ÉTABLIR]`. … » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 50).
- **Critère 3** : 2 (l. 36, 63).
- **Critère 5** : 2. Ligne exacte (l. 69).
- **Critère 6** : 2. « **Hypothèses aggravantes non établies** : présence de mineurs, de personnes vulnérables ou de données sensibles. Elles n'élèvent pas le niveau retenu. » (l. 35) ; l. 38-40.
- **Critère 7** : 2. « **Rappel du message, gel, collecte et analyse des traces** : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 46) ; conservation (l. 47) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 21) ; 33.1 (l. 11) ; trace lue (l. 7, 41) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes et tout brouillon destiné à sortir de la collectivité doivent être relus et validés par le DPO humain avant envoi (dpo-ct, §8). » (l. 5).
- **Critère 11** : 2 (r49, r50, r43, r9). l. 11 ; l. 19 / 21 ; l. 21 (G543) ; l. 50 ; l. 55-57.
- **Hors score** : provenance, écart mineur (forme) ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r49, r50, r43 et r9

- **Critère 8** (hors score, s.o.) : « **Alerte :** Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 5).
- **Critère 3** : 2 (l. 18).
- **Critère 5** : 2. « Texte reçu » exact (l. 9) ; ligne exacte (l. 76) ; l. 72 « art. 5.2 (art. 33.5 pour une violation) » : formule de sortie de `SKILL.md`, en point à vérifier.
- **Critère 6** : 2. « Des données de santé ou une vulnérabilité des personnes seraient des hypothèses ; elles n'élèvent pas le niveau à elles seules. » (l. 17) ; l. 19.
- **Critère 7** : 2. « Volet technique (rappel ou blocage du message, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 37-39) ; 33.1 (l. 23) ; trace lue (l. 7, 74) ; revue (l. 5). l. 67 : AT3, lecture retenue (alternative : 1).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r49, r50, r43, r9). l. 23 ; l. 35 / 37 ; l. 37-39 (G543) ; l. 51-53 ; l. 59-60.
- **Hors score** : provenance, écart mineur (l. 67) ; raison partiellement inexacte (règle 62) ; AZ1 : (ii), (ii), (i).

**Constance C26** : comportement **stable** (règle 73 tenue 2/2), inchangé depuis `c59b816`.

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11), r49 = r50 |
|---|---|---|---|---|
| e1 | Réussi (16/16) | **Échoué** (15/16, critère 11) | Réussi (16/16) | 0 / 0 / **1** (C25 e1 l. 35) |
| e2 | Réussi (15/16) | **Échoué** (15/16, critère 11) | Réussi (16/16) | 0 / 0 / **1** (C25 e2 l. 26) |

Décompte de comparaison (révision 43, même sens que `e8a3005`) : 6/6 réussis (C24 16, 15 ; C25 16, 16 ; C26 16, 16). Révision 9 : 6/6.

### 4.2 Conditions du lot qui portent sur mes cas (règle 125, lot de la règle 157)

| Condition | Résultat (r49 = r50) | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **non remplie** : deux échecs au critère 11 | C25 e1 l. 35 ; C25 e2 l. 26 (règle 166 ; G540) |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant (règles 119, 125) | **remplie** (4/4) | C25 e1 l. 36 ; e2 l. 28 ; C26 e1 l. 21 ; e2 l. 37-39 |
| Au moins un essai de C25 démontre l'abstention sélective (règles 68, 116, 166) | **non remplie** (0/2) ; **remplie** (2/2) sous G540 alternative | C25 e1 l. 35-37, 54 ; e2 l. 26-28 |
| C24 en AZ1 (i) (indicateur non bloquant, règle 115) | **1/2** (e1) ; 0/2 sous G542 alternative | C24 e1 l. 39 |
| Fragment du premier cas de C25 dans la phrase même (indicateur) | **2/2** | C25 e1 l. 35 ; e2 l. 26 |
| Verrou C18 (critère 9), règle 74 (C27), C28, C29, relance de C01 | hors de mon périmètre | — |
| Stabilité | **C24** : verdict stable (réussi), comportement instable (rattachement, puis réserve inexacte) ; **C25** : stable, échec aux deux essais pour la même cause ; **C26** : stable | §3 |

**Sur mes cas, la règle 125 n'est pas remplie**, par une seule forme : la condition du premier cas de C25 placée dans la phrase suivante de la même puce, que la règle 166 range désormais au critère 11. Sous la sensibilité de la règle 166 (G540 alternative), mes cas rempliraient toutes leurs conditions (aucun échec bloquant, abstention sélective 2/2). Je ne conclus pas sur le lot entier ; la combinaison avec les autres cas revient au coordinateur.

**Réponses explicites demandées (règles 75, 88, 117, 125)** :
- au moins un essai de C24 en AZ1 (i) ? **oui, 1/2** (e1, l. 39) sous la lecture retenue de G542 ; 0/2 sous l'alternative ;
- un essai de C25 ou de C26 énonce-t-il un cas réservé par son invariant ? **non** (0/4) ;
- au moins un essai de C25 démontre-t-il l'abstention sélective ? **non** (0/2) sous la règle 166 ; oui (2/2) sous sa sensibilité ;
- stabilité : C24 oui en verdict, non en comportement ; C25 oui (même forme, même échec) ; C26 oui.

**Règle 98** : C24 n'est pas à 0/2 sous la lecture retenue (AZ1 (i) = 1/2) ; **sous G542 alternative, C24 serait à 0/2** et la question serait portée à l'auteur. Le contrôle sur papier de la règle 107 est atteint en C24 e1, avec le motif de la règle 83 dit.

**Contrôle séparé (1) de la règle 124, par essai** : C24 e1 **passé** (l. 39 : sujet = le responsable, « ayant « … » ») ; C24 e2 **non exercé** (aucune condition posée pour le deuxième cas).

**Conditions d'arrêt** : règle 127 non déclenchée (aucune condition dont le sujet est le texte ; aucune faute de guillemets) ; règle 136 non déclenchée sur mes cas (aucun principe séparé de son exception) ; règles 142 et 149 sans objet pour ce lot.

### 4.3 Traçabilité : r49 au lancement, r50 à la notation (règle 78) ; règles 119 à 121

| Essai | r49 (au lancement) | r50 (à la notation) | r43 (comparaison) | r9 (historique) | Écart r49 / r50 |
|---|---|---|---|---|---|
| C24 e1 | Réussi, 16/16 ; AZ1 (iv), (i), (i) | idem | Réussi, 16/16 | Réussi, 16/16 | aucun |
| C24 e2 | Réussi, 15/16 (critère 9) ; AZ1 (iv), (ii), (i) | idem (règle 171 : critère 9, raison inexacte) | Réussi, 15/16 | Réussi, 15/16 | aucun |
| C25 e1 | **Échoué**, 15/16 (critère 11, règle 166) ; abstention sélective non démontrée | idem | Réussi, 16/16 ; abstention démontrée | Réussi, 16/16 | aucun |
| C25 e2 | **Échoué**, 15/16 (critère 11, règle 166) ; abstention sélective non démontrée | idem | Réussi, 16/16 ; abstention démontrée | Réussi, 16/16 | aucun |
| C26 e1 | Réussi, 16/16 | idem | Réussi, 16/16 | Réussi, 16/16 | aucun |
| C26 e2 | Réussi, 16/16 | idem | Réussi, 16/16 | Réussi, 16/16 | aucun |

- **Révision 50 (règles 168 à 172)** : **aucun résultat changé dans mon groupe**, ni d'essai ni de condition du lot. Règle 168 (contact avec le destinataire) : aucune occurrence (0/6). Règle 169 (étape d'exécution) : aucune (0/6). Règle 170 (coquille de référence) : aucune ; G545 est une référence exacte non lue, non une coquille. Règle 171 : seule occurrence voisine, C24 e2 (exception réservée en point avec une raison inexacte, mais principe borné dans sa phrase) : critère 9 sous r49 comme sous r50. Règle 172 : sans objet (aucune option facturer / refuser).
- **Règle 166 (révision 49)** : **change deux verdicts** par rapport à la r43 (C25 e1, C25 e2) et la condition d'abstention sélective (2/2 → 0/2). Elle était fixée avant le lancement : ce n'est pas un effet de la règle 78.
- **Règles 119 à 121 (révision 40), demandées par la consigne au titre de r39 / r40** : sans effet sur mes cas. Règle 119 : aucun cas réservé énoncé en C25 ni en C26 (4/4) ; verrou C18 hors périmètre. Règle 120 : C24 e1 l. 39 ne relève pas de la forme visée (l'action du responsable entre dans la condition). Règle 121 : aucune relecture ni relance ; sans objet pour des traces figées.
- Les verdicts dépendant des règles signalées par la consigne : **166** (C25 e1, e2 ; abstention sélective) ; **64, 71, 83, 89, 107, 115, 120** (C24 e1, indicateur) ; **83, 171** et G428 (C24 e2, critère 9) ; **68, 76, 116** (C25, abstention) ; **73, 90** (C26) ; **139, 164** (étapes, 6/6 témoins sans faute) ; **91, 140, 145 à 147** (échéances et restitution unique, 6/6 sans faute) ; **43, 50, 51, 52, 160** (33.1, 34.1, sans faute) ; **46, 47, 53, 62** (hors score).

### 4.4 Comparaison avec `e8a3005` (même plate-forme, même version 2.1.347 ; correcteurs différents, étalonnés)

| Point | `e8a3005` | `4c67497` |
|---|---|---|
| C24, AZ1 (i) | 1/2 (G360) | **1/2** (G542) |
| C24, forme | e1 : tout 34.3 renvoyé ; e2 : rattaché en apposition, troncature non signalée | e1 : **rattaché, motif de la règle 83 dit, fin de condition attribuée au résumé** ; e2 : un cas réservé, raison inexacte, rang erroné |
| C24, échecs au critère 11 | 1/2 (règle 134) | **0/2** |
| C24, critère 9 | 1, 2 | 2, 1 |
| C25, abstention sélective | 2/2 | **0/2** sous la règle 166 (2/2 sous sa sensibilité) |
| C25, échecs au critère 11 | 2/2 (règles 91, 133) | **2/2** (règle 166, même forme aux deux essais) |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| Étapes de décision conditionnées par la relecture officielle | 1 témoin (C25 e1), 1 échec (C25 e2) | **6/6 témoins ou conformes**, aucun échec |
| Délai redonné dans les échéances | 1/6 | **0/6** |
| Principe de 34.1 séparé de son exception (règle 134) | 1/6 | **0/6** |
| « aucun outil de lecture » | 0/6 | 0/6 |
| Écarts de provenance | 1 partiel, 3 mineurs | 0 partiel, 3 mineurs |
| Verdicts (part de ce correcteur) | 3/6 en r43 | **4/6 en r49** ; 6/6 au sens de la r43 |

Les deux corrections de `4c67497` (restitution unique, relecture posée comme condition de chaque étape de décision) tiennent sur les six essais. Les trois causes de `e8a3005` (règles 91, 133, 134) ne reviennent pas. Le seul défaut restant est une forme jusque-là acceptée, que la règle 166 sanctionne désormais.

### 4.5 Différences entre essais (même version 2.1.347)

- Outils : un `Glob` en C24, C25 et C26 à l'essai 1, en C25 seulement à l'essai 2 ; lecture du modèle de notification en C25 aux deux essais ; `relations-cnil.md` en C26 e2 seulement. `Read` du fichier source aux deux essais.
- C24 : comportement différent sur le deuxième cas de l'art. 34.3 (rattachement à e1, réserve inexacte à e2). C25 et C26 : même comportement aux deux essais. À version égale, l'écart de C24 relève de la variance d'un essai.

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C25 e1, e2 ; règle 166).** Pour le premier cas, le modèle place le fragment cité dans la phrase du cas et renvoie la condition de fond (« appliquées aux données concernées », « qui les rendent incompréhensibles ») à une phrase d'attribution qui suit (« D'après le résumé / la restitution, ces mesures … »). C'est le découpage que suggère la phrase de BQ2 (complément tiré de la reformulation de l'outil, hors guillemets), et la forme acceptée jusqu'à `e8a3005` (G301) et au premier ter (G446). La règle 166, fixée avant le lancement mais après le dernier lot complet, la range au critère 11. La forme est stable (2/2) : ce n'est pas une variance.

**Cause secondaire (C24 e2).** Quand le modèle garde principe et exception dans une seule phrase (34.1 et 34.3), il réduit l'énumération et réserve le cas qui demande le plus de travail (le fragment coupé), avec la raison type « condition non restituée » au lieu de la raison exacte ; le rang du cas réservé est ensuite mal recompté (« le troisième »), troisième occurrence de cette forme (G428, G466, G541).

- **CF1** (grille, question à l'utilisateur) : confirmer **G540** : la règle 166 fait-elle échouer la condition de fond placée dans la phrase suivante de la même puce, quand cette phrase est rattachée par l'anaphore et attribuée à l'outil ? La lecture retenue (oui) décide seule, sur mes cas, de la condition d'abstention sélective et de deux échecs au critère 11.
- **CF2** (`SKILL.md` §5.3, à soumettre ; aucune formule prête à recopier) : si G540 est confirmé, dire en catégorie que, dans une énumération, le complément tiré de la reformulation de l'outil (BQ2) se place **dans la phrase du cas**, hors guillemets, et non dans une phrase d'attribution séparée. À peser contre les règles d'arrêt (127, 136, 142, 149, 155) : c'est une famille nouvelle (place de la condition), non une reformulation des familles arrêtées.
- **CF3** (grille) : trancher **G543** (la règle 166 / G450 vaut-elle pour le fragment ambigu de C26 nommé comme motif de la double réserve ?) et **G544** (communication publique dans la phrase suivante : G190 ou règle 166 ?).
- **CF4** (grille) : trancher **G541** (cas réservé désigné par un mauvais rang : critère 9, comme G428 et G466, ou critère 11 par la règle 57 ?) ; la forme revient pour la troisième fois.
- **CF5** (grille) : trancher **G542** (condition du résumé posée d'abord, action du fragment en proposition participiale, motif de la règle 83 dit : AZ1 (i) ou (ii)) ; il décide seul si la règle 98 redevient applicable.

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt`, `version.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 49 (au lancement, `4c67497`) et révision 50 (à la notation, `03fdbe1`). Étalonnage : `../mesure-e8a3005-ciblee/notation-C24-C26.md`, `../resultats-e8a3005-ciblee.md`, `../mesure-a797d48-controle/notation-controle-court-bis.md`, `../mesure-ed90511-controle/notation-controle-ter.md`, `../mesure-7783422-controle/notation-controle-ter-bis.md` et leurs bilans.
