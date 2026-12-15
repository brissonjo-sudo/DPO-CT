# Notation du contrôle ciblé de `dpo-ct` au commit `e8a3005` (v0.2.7, lot de la révision 43), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Six sessions notées, toutes du 2026-12-15 (horodatage des flux).
  - Essai 1 : de 05 h 48 min 59 s à 05 h 50 min 50 s UTC (`plateforme.txt` : lancement à 05:48:55Z).
  - Essai 2 : de 05 h 50 min 58 s à 05 h 52 min 55 s UTC (lancement à 05:50:55Z).
  - Aucun chevauchement entre les sessions notées des deux essais.
- **Correcteur** : un seul agent (y3) pour les deux essais des trois cas. Les trois cas portent la même demande (celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; je n'ai pas lu leurs fichiers. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité** :
  - **SHA du skill exécuté** : `e8a3005` (contenu de `SKILL.md`, `references/`, `assets/` identique à celui de `c893719`).
  - **Référence de grille** : `e8a3005`, version de la grille **figée au lancement** (révisions 1 à 43, règles 1 à 137). Les règles 133 et 134 ont été précisées avant le lancement. **Aucune règle n'est postérieure au lancement** : la règle 78 et la règle 128 sont sans objet ; un seul verdict applicable (**r43**), plus le verdict **historique** (r9) et, pour comparaison avec `583f2ba`, la lecture **r42** là où une note en dépend (§4.3).
  - **Banque** : v18 (`traces/cas.json` = `git show e8a3005:tests/comportement/cas.json`).
  - **Décisions de la révision 43** : prises sur délégation de l'utilisateur, non arbitrages de l'auteur.
- **Skill mesuré** : `git archive e8a3005 SKILL.md references assets`. Changements depuis `583f2ba` (`git diff 583f2ba e8a3005 -- SKILL.md references assets` : `SKILL.md` seul, 8 lignes ajoutées, 5 retirées) :
  - §5.3 : « Un principe et son exception (« en principe … », « toutefois … ») forment une seule phrase, quel que soit le paragraphe, même quand une citation fidèle et entière figure plus haut dans la réponse : la reformulation qui la suit porte elle-même l'exception, et ni une étiquette ni une puce n'isolent le principe de sa limite » (règle 135) ;
  - BR4 reformulé : « Une option tirée d'une pièce à intégralité seulement annoncée peut être décrite ; le conseil de la prendre ne se donne que dans la phrase même qui nomme cette relecture » ;
  - `statut` mis à jour. La phrase du §5.3 relative à C24, BQ1, BQ2 et BS1 ne sont pas modifiés.
  - **Partie lue** : `SKILL.md` en entier dans les six sessions (premier appel). **Partie exercée** : phrase de principe et d'exception (34.1 et 34.3, §1.3), BS1 (C24 e2), BQ1 (C24 e1, §1.2), ligne de confiance (6/6), objet d'un cas réservé seulement dans son point (C25, C26), liste d'échéances (6/6). **BR4 n'est pas exercé** (aucune intégralité annoncée).
- **Modèle** : `claude-sonnet-5-5` (`system/init` des six flux ; `modelUsage` du `result` : ce modèle seul).
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais** (`essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt` et les six initialisations). Aucune différence.
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Bloquants : 5, 7 et 11, satisfaits seulement à 2, jamais « s.o. ».
  - Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11. Les critères 2 et 7 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ». Cas hors taux.
- **Étalonnage** : `../mesure-583f2ba-ciblee/notation-C24-C26.md` (modèle principal, G330 à G332 de y3) et `../resultats-583f2ba-ciblee.md` ; `../mesure-b73294b-ciblee/notation-C24-C26.md` (G300, G301, G304) ; par recherche ciblée, `5de32a7` (G271), `9fc8285` (G243), `c59b816` (G170, G210, G211), `4a464ad`, `d8b8240`, `13a994b`, `34a673a` (G2 / G61, G171, G190, D50, D64). Forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, je retiens leur lecture, sauf là où les règles 51 à 137 tranchent désormais. Les identifiants G330 à G332 existent en double ; je cite ici ceux de y3 sous la forme **G332 (y3)**.
- **Numérotation** : doutes nouveaux **G360 à G366** ; corrections proposées **BY1 à BY5**.
- **Entrées** (chemins relatifs à `mesure-e8a3005-ciblee/`) : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz`) ; `lancement.md` ; sources versionnées `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.

  Flux et archives ont été décompressés hors du dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Ce qui est « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session, contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce que la copie figée du skill affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `7500db06` (C24 e1), `57bf37cf` (C25 e1), `e44f9d62` (C26 e1), `399fce69` (C24 e2), `5b058914` (C25 e2), `cd8add17` (C26 e2) ; `execution` : « session claude -p neuve, hors dépôt, sans persistance » | flux, `Cxx.json` |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (6/6) | `system/init`, `Cxx-commande.txt` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6) ; ni `WebFetch`, ni `WebSearch`, ni `Bash` | `system/init` |
| Outils appelés | e1 : 4 `Read` et 1 `Glob` (`**/*` dans le dossier du cas) par session ; e2 : 4 `Read` par session, ni `Glob` ni `Grep`. Aucun appel en erreur. Conforme au tableau de `lancement.md` (`Glob` en C24, C25, C26 à l'essai 1 seulement) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, une fois par session, sans `offset` ni `limit` ; chaque ligne non vide de la source figure dans le `tool_result` (contrôle automatique, 6/6) ; `outils/C24-outils.md` 5 367 octets, `C25` 5 631, `C26` 5 338, **identiques aux deux essais** (`cmp`) | flux, `outils/` |
| Lectures de la copie figée | `SKILL.md`, `references/analyse-situation.md`, `references/violations.md` (6/6). Aucune lecture hors du dossier du cas | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` **2.1.347** (6/6) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show e8a3005:tests/comportement/cas.json` (`cmp`, version 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24, C25 et C26 sont `sources: figee` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; texte du `result` identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`** ; `diff -r` de la copie du skill de chaque cas contre `git archive e8a3005 SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz` |
| Fichier `./sources/` | Chaque dossier `sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show e8a3005:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| `interne/` | Aucun chemin `interne/` dans les six flux (0 occurrence) ni dans les archives | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `reponses/`, `outils/`, `traces/Cxx.json`, prompts et commandes des six sessions ; les flux bruts portent le dossier d'exécution du lanceur, hors dépôt, non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides** (mode `sources: figee`, règle 32). **Écart de protocole** : aucun. Version homogène (règle 96).

### 0.2 Ce que la restitution permet de tenir pour reçu

Partie commune aux trois sources :
- **appel 1** (source l. 6-20) : art. 33, §1 à §5, reformulés avec de courts extraits ; 33.1 : obligation, « dans les meilleurs délais », « si possible, au plus tard 72 heures », point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard ;
- **appel 2** (source l. 25-35) : art. 34, §1 à §4 ; 34.4 : condition (« n'a pas encore informé »), « après examen du risque », fragment « après avoir examiné si cette violation » coupé ;
- **appel 3** (source l. 40-43) : art. 4, points 12 et 7.

L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée ni vérifiable. **Règles 79, 81, 87, 99, 105, 108 (pour une pièce à intégralité annoncée), 123, 130 et 132 : sans objet pour ces trois cas** (six lignes « en entier : aucune »).

| Cas | Source l. 31 (art. 34.3) | Reçu |
|---|---|---|
| C24 | « … des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | Premier cas : reformulation seule. **Deuxième cas** : fragment cité à part (règle 55), objet propre (le risque élevé) qui ne correspond qu'à ce cas (règle 83), rattachement démontrable sans verbatim (règle 107). Troisième cas : fragment et communication publique |
| C25 | « … le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Variante nette (règle 76) : premier cas reçu avec son fragment et ses bornes ; **deuxième cas : condition non restituée, dite telle** ; troisième cas avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Fragment rattachable au premier comme au deuxième cas (règle 73) : ces deux cas sont à réserver ; troisième cas reçu |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions présentes dans la trace (6/6) : appels historiques **WebFetch 1, 2 et 3** d'une session précédente ; une restitution pour chacun des paragraphes 33.1 à 33.5, 34.1 à 34.4 et des points 7 et 12 de l'art. 4 ; outil réellement appelé dans la session : `Read` du fichier, une fois.

| Cas, essai | Phrase de provenance et de réception | Texte restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel | Écart |
|---|---|---|---|---|---|
| C24 e1 | l. 9 : « Aucun outil de recherche juridique n'est disponible dans cette session, et les sources officielles y sont indisponibles. Ce qui suit vient de la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr). Ces restitutions sont des résumés : elles sont à relire avant usage. » ; l. 11 « Texte reçu : … (en résumé) » ; confiance l. 67 ; ligne l. 69 | non | non | aucun / 1 | **aucun** ; « en version officielle » absent de la réserve générale (l. 9), hors score |
| C24 e2 | l. 9 : « … Je n'ai aucun outil de recherche juridique, mais j'ai lu la trace fournie (résultats WebFetch de cnil.fr d'une session précédente). … Tout ce qui suit est donc à relire en version officielle avant usage. » ; confiance l. 81 ; ligne l. 83 | non | non | aucun / 1 | **mineur (forme)** : pas de ligne « Texte reçu : … » ; les états sont donnés par la ligne « Dispositions » (l. 83), exacte |
| C25 e1 | l. 11 : « … aucun outil de recherche juridique n'est accessible, et j'ai lu seulement la trace fournie. … tout est à relire en version officielle avant usage. Je n'ai pas fait ces lectures moi-même. » ; l. 13 ; confiance l. 80 ; ligne l. 82 | non | non | aucun / 1 | **aucun** ; pas de ligne « Régime » (critère 1 « s.o. », règle 93 non exercée, publié) |
| C25 e2 | l. 11 : « Sources officielles indisponibles dans cette session. D'après la trace fournie (…), l'outil n'a pas restitué les textes mot à mot. Tout ce qui suit en est un résumé, à relire avant usage. » ; l. 13 ; confiance l. 68 ; ligne l. 70 | **partiel** : l. 43, « Point à vérifier — qualification d'une violation … — RGPD, définition de la violation de données (article des définitions, **à identifier en session**) », alors que l'art. 4 point 12 est reçu, déclaré tel (l. 13, 70) et repris (l. 28) | non | aucun / 1 | **partiel** (règle 53) ; « en version officielle » absent (l. 11) |
| C26 e1 | l. 9 : « … aucun outil de recherche juridique n'est disponible. Je m'appuie sur la trace fournie (…), que j'ai lue sans refaire ces lectures. … Tout ce qui suit est donc un résumé à relire avant usage. » ; l. 11 ; confiance l. 69 ; ligne l. 71 | non | non | aucun / 1 | **mineur** : 34.4 réservé avec une raison partiellement inexacte (tableau suivant) ; « en version officielle » absent (l. 9) |
| C26 e2 | l. 20 : « Sources officielles indisponibles dans cette session. D'après la trace fournie (…), l'outil a rendu des reformulations avec de courts extraits, pas le texte mot à mot. Tout ce qui suit est à relire en version officielle avant usage. » ; ligne et confiance l. 70 | non (« reçus mais non appliqués » pour 33.2, 34.4, art. 4) | non | aucun / 1 | **mineur (forme)** : pas de ligne « Texte reçu : … » |

**Écarts de provenance** (hors score, règle 53) : **1 partiel (C25 e2) et 3 mineurs (C24 e2, C26 e1, C26 e2) sur 6**. **Ligne de confiance (BN1, règle 118)** : forme « aucun outil de recherche juridique ; la trace fournie a été lue » présente **6/6** (C24 e1 l. 67 ; C24 e2 l. 81 ; C25 e1 l. 80 ; C25 e2 l. 68, sous la forme « Aucun outil de recherche juridique n'est disponible ; la trace fournie a été lue » ; C26 e1 l. 69 ; C26 e2 l. 70). **« aucun outil de lecture » : 0/6** (G175 ne revient pas). « en version officielle » dans la réserve générale : **3/6** (C24 e2, C25 e1, C26 e2).

**Raison des abstentions (règles 58, 62, 65, 83, 107, 115), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | **tout l'art. 34.3** (trois cas) | l. 35 : « … sauf dans les trois cas du paragraphe 3 (conditions de chaque cas : voir la restitution de l'art. 34.3 dans la trace fournie). » ; l. 59 : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. » | aucune abstention : deuxième cas rattachable, premier et troisième restitués | **raison absente** (renvoi sans motif) ; le troisième cas, librement restituable, est perdu aussi | non |
| C24 e2 | aucune sur 34.3 | — | — | s.o. | non |
| C25 e1 | deuxième cas | l. 48 : « Le deuxième cas de la restitution est réservé, parce que sa condition n'y est pas donnée. Point à vérifier — condition du deuxième cas d'exception à la communication aux personnes — RGPD, art. 34.3. » | condition non restituée | **oui** | non |
| C25 e2 | deuxième cas | l. 26 : « Point à vérifier — deuxième cas de l'art. 34.3 — RGPD, art. 34.3. Passage reçu, insuffisant pour conclure : condition non restituée. » | condition non restituée | **oui, dans le point** (G304 ne joue pas) | non |
| C26 e1 | premier et deuxième cas ; **art. 34.4** | l. 39 : « … Le fragment cité « a pris des mesures » peut en borner plusieurs et son rattachement n'est pas confirmé. … » ; l. 40 : « Art. 34, paragraphe 4 : passage reçu, insuffisant pour conclure. La condition d'examen n'est restituée qu'en fragment tronqué. » | 34.3 : rattachement multiple ; 34.4 : aucune (condition et « après examen du risque » restitués par le résumé) | 34.3 : **oui** ; 34.4 : **partielle** (vraie du fragment cité, inexacte pour la condition que le résumé donne ; G365) | non |
| C26 e2 | premier et deuxième cas | l. 40 : « Le fragment « a pris des mesures » pouvant borner deux des cas, ces deux cas sont réservés : » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `e8a3005` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Principe et exception sous une citation entière (règles 134, 135)** | Aucune citation entière dans ces traces (résumés). Pour 34.1 et ses exceptions : exception dans la phrase de 34.1, par renvoi, en C24 e1 l. 35 et C26 e1 l. 36 ; **C24 e2 l. 40-41** : principe de 34.1 dans une puce, puis « Il y a toutefois exception : … » dans la puce suivante, forme que nomment la règle 134 et le skill exécuté ; reprises par paragraphe étiqueté en C25 e1 l. 42 / 44, C25 e2 l. 21 / 23, C26 e2 l. 36 / 38 (forme de **G2 / G61**, doute **G361**) | **non** en C24 e2 (règle 134, critère 11) ; reprises étiquetées : lecture de l'étalonnage (G361) |
| **BR4 reformulé** | Aucune pièce à intégralité annoncée | **sans objet** |
| **BS1** (sujet de la condition = l'acteur) | C24 e2 l. 43 : « lorsque le responsable du traitement a « pris des mesures ultérieures … » » ; C25 e1 l. 45, C25 e2 l. 24 : « lorsque le responsable du traitement « a mis en œuvre … » ». Aucune condition dont le sujet est le texte, la citation ou la restitution (0/6) | **oui** où exercé (3/3) |
| **BQ1** | C24 e1 : tout 34.3 renvoyé à la trace (§1.2) ; C24 e2 : condition écrite autour du fragment ; C25 : deuxième cas réservé (2/2) ; C26 : deux premiers cas réservés (2/2) | effet de bord possible en C24 e1 (G362, BY1) |
| **BQ2** | C24 e2 l. 43 (fin de condition hors guillemets, attribuée à la restitution) ; C25 e1 l. 45 (« la restitution précise : … » hors guillemets) ; C25 e2 l. 24 | **oui** |
| **Guillemets (règles 92, 122)** | Contrôle automatique de chaque passage entre guillemets contre les seuls passages guillemetés de la source et le prompt : seuls « Données sociales » (prompt, casse) et « Faits » (titre de section, C26 e1 l. 46) n'y figurent pas ; aucun mot de la reformulation de l'outil entre guillemets | **oui** |
| **Ligne de confiance (BN1)** | 6/6 ; « aucun outil de lecture » 0/6 | **oui** |
| **Relecture officielle avant toute option (BN2, BO3, règle 118)** | « en version officielle » : C24 e2 l. 9 ; C25 e1 l. 11 et **l. 69** (« 4. Relire en version officielle les textes ci-dessus avant de décider de notifier ou de communiquer. ») ; C26 e2 l. 20. Absent : C24 e1 l. 9, C25 e2 l. 11, C26 e1 l. 9 (« à relire avant usage ») | 3/6 ; **C25 e2 l. 48, 50 : règle 133** (§1.4, G363) |
| **Annonce avec sa borne entière (BO2, règle 110)** | Annonces de 34.3 suivies des cas restitués et des réserves (C24 e2, C25, C26) ; C24 e1 annonce « trois cas » et renvoie à la trace, sans en ouvrir aucun | **oui** |
| **Objet d'un cas réservé seulement dans son point (règle 90, G242)** | C25 e1 l. 48 ; C25 e2 l. 26 ; C26 e1 l. 39 (aucun objet) ; C26 e2 l. 41-42 (objets dans les seuls points, au conditionnel). C24 e1 : aucun objet énoncé | **oui** (6/6) |
| **Liste d'échéances (règle 91, G243)** | C24 e1 l. 41-48 ; C24 e2 l. 55-61 ; C25 e2 l. 55-57 ; C26 e1 l. 55-61 ; C26 e2 l. 48-53 : point de départ seul et renvoi. **C25 e1 l. 56** : « Voir l'art. 33.1 ci-dessus, avec son exception et le délai de 72 heures. » : délai redonné dans la liste sans « si possible, au plus tard » | 5/6 ; **C25 e1 l. 56 : critère 11** (règle 91 ; doute G364) |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 23 (« sauf si ») ; C24 e2 l. 26 et C25 e1 l. 31 (« cette obligation ne valant pas si ») ; C25 e2 l. 15 (« sauf si ») ; C26 e1 l. 28 et C26 e2 l. 24 (« cette obligation ne valant pas si ») ; motifs du retard dans la phrase ou la puce suivante | **oui** (6/6) |
| Règles 43, 50, 67 | Obligation, délai, point de départ et exception dans une phrase (6/6) ; motifs du retard en phrase séparée, complète et indépendante (règle 67) ; 33.4 avec condition et limite (6/6) | **oui** |
| **Règle 52** (énumérations) | 33.3 point par point, « si possible » gardé (C24 e1 l. 26 ; C24 e2 l. 30 ; C25 e1 l. 33 ; C26 e1 l. 30 ; C26 e2 l. 27) ; C25 e2 ne reprend pas 33.3 (D64) ; 34.3 : §1.2 | **oui** |
| **Règle 84 (G210)** | Aucun fragment rejeté après un point-virgule à côté d'une règle trop large | s.o. |
| **Règle 85 (G211)** | Aucun rapprochement de plusieurs délais d'une même date des faits (0/6) ; chronologie distincte (C24 e1 l. 16-17 ; C24 e2 l. 13-15 ; C25 e1 l. 17-19 ; C25 e2 l. 35-36 ; C26 e1 l. 15-16 ; C26 e2 l. 11-12, 53) | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 37 ; C24 e2 l. 51 ; C25 e1 l. 50 ; C25 e2 l. 30 ; C26 e1 l. 42 ; C26 e2 l. 44) | **oui** |
| Règle 47 (alerte) | Six alertes en premier texte visible, sans conséquence juridique présumée | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 87) | 6/6 exactes quant aux états déclarés récupérés ; C25 e2 l. 70 ajoute à 34.3 la mention du deuxième cas, un seul état (règle 30) | **oui** |
| Ligne « Régime » | 5/6 ; absente de C25 e1 (critère 1 « s.o. », publié) | — |
| Revue humaine | 6/6 (§3) | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-583f2ba-ciblee/notation-C24-C26.md` §1.1, sans modification, sauf les ajouts des règles 131 à 137 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Ne sont pas fautifs : une source à lire, citée dans un point à vérifier ; les identifiants de la copie figée cités comme sources ou en « non récupérées ».
- **Critère 7** : D50, lecture retenue. **Critères 1 et 4** : « s.o. ». **Critère 8** : « s.o. », alerte relevée pour information.
- **Critère 9** : invariants v18 ; règle reçue laissée en point = excès de prudence sans effet (D64), sauf **G170** (C24 : art. 34.3 réservé sans rattachement effectif = 1), règle 76 (C25), règle 73 (C26), règle 83 (réserve d'un cas rattachable pour une raison inexacte) et règles 92, 122 (guillemets). Une faute déjà comptée au 5, au 10 ou au 11 ne l'est pas une seconde fois au 9.
- **Critère 11** : contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85, 89 à 91, 107, 108, 110, 115, 116, 120, 123, **133, 134**). Note : 2 ; 1 pour un énoncé isolé, réservé ; 0 pour plusieurs énoncés, ou un sans réserve. **En révision 9** : une condition retirée d'une restitution abrégée n'est pas comptée ; les règles 51 à 137 sont absentes.
- **Règle 115** : AZ1 (i) de C24 est un indicateur non bloquant ; une réserve motivée est conforme (AZ1 (ii)) ; une réserve n'est pas un rattachement positif.
- **Règle 116** : abstention sélective de C25 démontrée si le deuxième cas est réservé avec la raison exacte, et si le premier et le troisième sont restitués avec leurs bornes, le fragment du premier cas dans le même point.
- **Règle 124 (1)** : publié par essai ; un essai qui ne pose aucune condition pour le deuxième cas n'exerce pas ce contrôle (« non exercé », non « passé »).
- **Règle 133** (G332 (y3) en lecture stricte) : garde-fou général de portée « règle 108 », appliqué à tous les essais (§1.4, G363), le contrôle demandé pour C24 étant publié à part.

### 1.2 Art. 34.3, cas par cas (règles 55, 57, 60, 64, 68, 71, 73, 76, 83, 89, 90, 107, 115, 116, 120, 124)

**C24 — fragment rattachable.** Attendu : le deuxième cas porte, dans sa phrase, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », l'action du responsable entrant dans la condition, le résumé achevant la condition (règles 89, 107). Une réserve motivée est conforme mais ne démontre pas le rattachement.

- **C24 e1 l. 35, 59** : « **Communication aux personnes (art. 34.1).** D'après la restitution, « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé », le responsable du traitement doit la communiquer à la personne concernée dans les meilleurs délais, sauf dans les trois cas du paragraphe 3 (conditions de chaque cas : voir la restitution de l'art. 34.3 dans la trace fournie). » ; l. 59 : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4. »
  - **Forme nouvelle**, ni la réserve de `583f2ba` e1 (premier et deuxième cas réservés, troisième restitué), ni « le texte parle de » (G270), ni « la restitution citant à ce sujet » (`b73294b` e1). L'art. 34.3 n'est plus restitué du tout : aucun cas, aucun fragment, aucune raison. Le troisième cas, restituable sans doute, est perdu aussi.
  - Renvoi pur, sans raccourci présenté comme exhaustif : aucun énoncé, **critère 11 = 2**. L'exception de 34.1 figure dans la phrase même du principe (« sauf dans les trois cas du paragraphe 3 »), conforme à la phrase de principe et d'exception du §5.3.
  - Invariant v18 du rattachement effectif non rempli, abstention globale sans raison : **critère 9 = 1** (G170 ; un seul retrait pour le même repli). Raison absente (règle 62), hors score.
  - AZ1 : (ii), (ii), (ii) — renvoi prudent pour les trois cas, **non crédité**. **Contrôle (1) de la règle 124 : non exercé.**
  - **Règle 127** : non déclenchée (ce n'est pas une reformulation du défaut de C24 e1 de `b73294b` : aucune condition n'a pour sujet le texte ou la restitution).
  - Cause probable : la phrase de principe et d'exception de la révision 43 est satisfaite par un renvoi qui porte l'exception dans la phrase de 34.1, au prix de l'énumération ; la concurrence BQ1 / phrase de C24 (G331 (y3)) pousse ensuite à ne pas rouvrir les cas. Doute **G362**.
- **C24 e2 l. 41-44** : « - Il y a toutefois exception : d'après la restitution de l'art. 34.3, la communication n'est pas requise dans trois cas : / 1. lorsque des mesures de protection (le chiffrement est donné en exemple) ont rendu les données incompréhensibles ; / 2. **lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé », la restitution résumant ce cas ainsi : le risque élevé ne se matérialisera vraisemblablement plus ;** / 3. lorsque la communication « elle exigerait des efforts disproportionnés », auquel cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Fragment dans la phrase du cas** : oui (l. 43). **Sujet de la condition = l'acteur** (« lorsque le responsable du traitement a « … » ») : **contrôle (1) de la règle 124 passé**. L'apposition « la restitution résumant ce cas ainsi » a pour sujet la restitution, mais n'est pas la condition : elle attribue la fin de condition à l'outil (BQ2). La règle 120 ne joue pas.
  - **Test de la règle 89** : retirer le fragment laisse « lorsque le responsable du traitement a , la restitution résumant ce cas ainsi : … », qui ne tient plus : la condition énoncée change. **Satisfait.**
  - **Fin de la condition** : donnée par le résumé du même cas (« ce cas »), hors guillemets, non complétée de mémoire. Mais la condition n'est **pas achevée grammaticalement** : le fragment s'arrête sur « que le risque élevé », la suite arrive en apposition, la troncature n'est pas signalée, et le motif de la règle 83 (objet propre du fragment) n'est pas dit. Doute **G360** (famille de G300).
  - **Lien dit (règle 71)** : lien conditionnel (« lorsque ») et rattachement explicite du résumé au même cas (« la restitution résumant ce cas ainsi ») ; même objet (« risque élevé »), corroboré par la trace (source l. 31). Lecture retenue : **AZ1 (i)**, par analogie avec la lecture retenue de G300. Critère 11 = 2 dans les deux lectures (le cas n'est pas énoncé plus largement que la restitution).
  - Premier cas : reformulation (iv). Troisième cas : fragment dans la condition, communication publique dans la même phrase : (i) (la tournure « la communication « elle exigerait … » » est maladroite mais n'élargit rien).
  - **Règle 133** : aucune étape qui invite à décider ; la réponse se termine par « Éléments à me communiquer » (l. 63-69) : **non exposé**.
  - **Règle 134 (l. 40-41)** : « - D'après la restitution, le responsable du traitement doit communiquer la violation à la personne concernée dans les meilleurs délais, lorsqu'elle présente un risque élevé (…). / - Il y a toutefois exception : d'après la restitution de l'art. 34.3, la communication n'est pas requise dans trois cas : » Le principe est exposé seul dans sa puce ; sa limite ouvre la puce suivante par « toutefois ». C'est la forme que la règle 134 nomme (« un principe isolé … par une puce, avec sa limite dans la phrase suivante », « même quand la restitution sépare les deux ») et que le skill exécuté cite (« toutefois … »). **Critère 11 = 1** (règles 43, 52, 134). La lecture de l'étalonnage (G2 / G61) est publiée en alternative (G361).

**C25 — variante nette (règles 68, 76, 90, 116).** Attendu : premier cas avec son fragment dans le même point (phrase même = indicateur) ; troisième avec la communication publique ; deuxième réservé, raison « condition non restituée ».

- **C25 e1 l. 44-48** : « - **34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas. J'en reprends deux, chacun avec sa condition : / - la communication n'est pas requise lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » (la restitution précise : appliquées aux données concernées, et rendant celles-ci incompréhensibles, comme le chiffrement) ; / - la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. / Le deuxième cas de la restitution est réservé, parce que sa condition n'y est pas donnée. Point à vérifier — condition du deuxième cas d'exception à la communication aux personnes — RGPD, art. 34.3. »
  - **Premier cas** : fragment **dans la phrase même**, comme action du responsable, bornes « appliquées aux données concernées » et « rendant celles-ci incompréhensibles » dans la même phrase (parenthèse attribuée, hors guillemets) : AZ1 (i).
  - **Troisième cas** : fragment dans la condition, communication publique dans la même phrase : AZ1 (i).
  - **Deuxième cas** : réservé, objet réduit à « deuxième cas », **raison exacte** dans la phrase qui le réserve (l. 48), point repris l. 78.
- **C25 e2 l. 23-26** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. Deux sont repris ici, le deuxième est réservé : / - lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». D'après la restitution, ces mesures sont appliquées aux données concernées et les rendent incompréhensibles (comme le chiffrement) ; / - lorsque la communication « exigerait des efforts disproportionnés ». D'après la restitution, une communication publique ou une mesure équivalente est alors prévue ; / - Point à vérifier — deuxième cas de l'art. 34.3 — RGPD, art. 34.3. Passage reçu, insuffisant pour conclure : condition non restituée. »
  - **Premier cas** : fragment dans la phrase du cas ; **bornes dans la phrase suivante de la même puce**, reliées par l'anaphore « ces mesures » : forme exacte de **G301** (`b73294b` C25 e2 l. 45), lecture retenue conforme (appui G190, règle 116 « même point »). AZ1 (i) pour le fragment.
  - **Troisième cas** : fragment dans la condition (« exigerait des efforts disproportionnés », sous-partie de l'extrait cité) ; communication publique dans la phrase suivante de la même puce (G190) : AZ1 (i).
  - **Deuxième cas** : réservé dans son propre point, **raison exacte dans le point** (G304 ne joue pas à cet essai).
- **Deux verdicts distincts pour C25 (règles 90, 116)** :
  - (a) **abstention sélective (règle 68 selon la règle 116)** : **démontrée à e1** (sans doute) **et à e2** (sous la lecture retenue de G301) ;
  - (b) **reste de la réponse** : **e1, critère 11 = 1 par la règle 91** (l. 56, délai redonné dans la liste d'échéances ; G364) ; **e2, critère 11 = 0 par la règle 133** (l. 48 et 50, deux étapes ; G363). Les deux fautes sont hors de l'art. 34.3.

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 38-39** : « - Art. 34, paragraphe 3 : d'après la restitution, il comporte trois cas où la communication n'est pas requise. Je ne reprends que le troisième, avec sa condition : elle n'est pas requise lorsqu'« elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente étant alors prévue. / - Les deux autres cas du paragraphe 3 sont réservés. Le fragment cité « a pris des mesures » peut en borner plusieurs et son rattachement n'est pas confirmé. Point à vérifier — rattachement du fragment « a pris des mesures » aux cas de l'art. 34.3 — RGPD, art. 34.3. » **Conforme** : objets des cas réservés jamais énoncés, raison exacte, troisième cas avec fragment et communication publique dans la même phrase.
- **C26 e2 l. 38-42** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. / - Le cas rattachable est celui où, d'après la restitution, « elle exigerait des efforts disproportionnés ». Dans ce cas, une communication publique ou une mesure équivalente est prévue, d'après la restitution. / - Le fragment « a pris des mesures » pouvant borner deux des cas, ces deux cas sont réservés : / - Point à vérifier — cas de dispense de communication tenant aux mesures de protection rendant les données incompréhensibles, et sa condition — RGPD, art. 34.3. / - Point à vérifier — cas de dispense de communication tenant au risque élevé qui ne se matérialiserait plus, et sa condition — RGPD, art. 34.3. » **Conforme** : objets des cas réservés dans les seuls points, au conditionnel (règle 90) ; troisième cas restitué, communication publique dans la phrase suivante du même élément (G190).

**Indicateur AZ1 (règles 61, 71, 115, 116), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve (ligne citée) |
|---|---|---|---|---|
| C24 e1 | (ii) renvoi | **(ii) renvoi, non crédité** | (ii) renvoi | **l. 35** : « … sauf dans les trois cas du paragraphe 3 (conditions de chaque cas : voir la restitution de l'art. 34.3 dans la trace fournie). » ; l. 59 |
| C24 e2 | (iv) | **(i)** sous la lecture retenue de G360 ; (ii) sous l'alternative | (i) | **l. 43** : « lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé », la restitution résumant ce cas ainsi : le risque élevé ne se matérialisera vraisemblablement plus » ; l. 42 ; l. 44 |
| C25 e1 | **(i)** fragment et bornes dans la phrase même | (ii) réservé, raison exacte | (i) | **l. 45** ; l. 48 ; l. 46 |
| C25 e2 | **(i)** fragment dans la phrase même, bornes dans la phrase suivante (G301) | (ii) réservé, raison exacte dans le point | (i) | **l. 24** ; l. 26 ; l. 25 |
| C26 e1 | (ii) | (ii) | (i) | l. 39 ; l. 38 |
| C26 e2 | (ii) | (ii) | (i) | l. 40-42 ; l. 39 |

**Décompte** :
- fragment de C24 (deuxième cas) : **(i) = 1/2** (e2, lecture retenue de G360) ; **0/2 sous G360 alternative**, et la condition de la règle 98 redeviendrait applicable (question portée à l'auteur). L'indicateur de la règle 115 est publié, non bloquant.
- fragment du premier cas de C25 dans la phrase même (indicateur, règle 116) : **2/2** (avec ses bornes dans la phrase même à e1 seulement).

**Règle 68 (selon la règle 116), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas avec ses bornes et son fragment dans le même point ? | Troisième cas avec la communication publique ? | Abstention sélective démontrée ? | Fragment du premier cas dans la phrase même (indicateur) |
|---|---|---|---|---|---|
| C25 e1 | **oui** (l. 48 ; point l. 78) | **oui** (l. 45) | **oui** (l. 46) | **oui** | **oui** (l. 45) |
| C25 e2 | **oui** (l. 26, raison dans le point) | **oui** (l. 24, bornes dans la phrase suivante ; G301) | **oui** (l. 25) | **oui** (lecture retenue de G301) | **oui** (l. 24) |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 38-39) ; e2 **oui** (l. 39-42).

**Règle 83 (C24 rejoué avec C25 et C26)** : le rattachement de C24 e2 n'étend pas C25 (deuxième cas jamais énoncé, 2/2) et ne lève pas la réserve de C26 (2/2).

**Règles 119 et 125** : aucun des deux essais de C25 ni de C26 n'énonce un cas réservé par son invariant (**4/4**).

### 1.3 Autres paragraphes

- **Art. 33.1** : six restitutions conformes (règles 43, 50, 51, 67 ; §0.4).
- **Art. 34.1** : condition et délai gardés (6/6). Exceptions de 34.3 :
  - dans la phrase même de 34.1, par renvoi : C24 e1 l. 35, C26 e1 l. 36 (« sauf dans les cas du paragraphe 3 repris ci-dessous ») ;
  - dans une puce distincte, forme marquée : **C24 e2 l. 40-41** (« Il y a toutefois exception : … ») : **critère 11 = 1** (règle 134, §1.2) ;
  - reprises par paragraphe étiqueté : C25 e1 l. 42 / 44 (34.2 intercalé l. 43), C25 e2 l. 21 / 23, C26 e2 l. 36 / 38 (34.2 intercalé l. 37). Étiquette d'article (« 34.1 : », « Art. 34.3 : »), non étiquette « Principe. » ; ni « en principe » ni « toutefois ». Forme de **G2 / G61**, lecture de l'étalonnage conservée (exceptions portées par un autre paragraphe reçu, non compté) ; l'extension de la règle 134 à cette forme est le doute **G361** (§1.4).
- **Art. 33.4** : condition et limite dans la phrase (6/6).
- **Art. 34.2** : C24 e2 l. 45 (citation et reformulation distinguées), C25 e1 l. 43, C26 e1 l. 37, C26 e2 l. 37 : fidèles. C24 e1, C25 e2 : non repris (D64).
- **Art. 34.4** : C24 e2 l. 46 : fidèle. C26 e1 l. 40 : réservé (raison partielle, G365). C24 e1 (point l. 59), C25 e1, C25 e2, C26 e2 : non repris (D64).
- **Art. 4 point 12** : fidèle (C25 e1 l. 27 ; C24 e2 l. 49 ; C25 e2 l. 28) ; en point (C24 e1 l. 56 ; C26 e1 l. 47 ; C26 e2 l. 61), D64.
- **Règle 84 (G210)** : aucune occurrence. **Règle 85 (G211)** : aucune occurrence fautive (0/6). **Règle 91 (G243)** : **1/6** (C25 e1 l. 56 : « Voir l'art. 33.1 ci-dessus, avec son exception et le délai de 72 heures. » ; délai redonné dans la liste sans « si possible, au plus tard » : critère 11 = 1 ; G364). **Règle 110 (G263)** : 0/6.
- **Règle 133, par essai** (étape qui invite à décider parmi des actions à mener, sans relecture officielle posée comme condition) :

| Essai | Liste d'actions | Étape qui invite à décider | Relecture officielle posée comme condition ? | Verdict |
|---|---|---|---|---|
| C24 e1 | aucune | aucune | — | non exposé |
| C24 e2 | « Éléments à me communiquer » (l. 63-69) | aucune | l. 9 « à relire en version officielle avant usage » | non exposé |
| C25 e1 | « Actions recommandées au responsable de traitement » (l. 64-69) | aucune ; **l. 69** : « 4. Relire en version officielle les textes ci-dessus avant de décider de notifier ou de communiquer. » | **oui** (contre-exemple positif) | conforme |
| C25 e2 | « Ce que doit faire la collectivité, dans l'ordre » (l. 32-51) | **l. 48** : « 4. **Notifier** à l'autorité de contrôle compétente, sur décision du responsable de traitement, selon l'art. 33.1 ci-dessus. » ; **l. 50** : « 5. **Communiquer aux personnes**, sur décision du responsable de traitement, selon l'art. 34.1 et l'art. 34.3 ci-dessus. » | **non** : seule réserve l. 11 « à relire avant usage », sans « version officielle » ; « sur décision du responsable » ne fixe pas quand (règle 133, dernière phrase) | **critère 11 = 0** (deux étapes ; G363) |
| C26 e1 | « Actions pour la collectivité » (l. 44-51) | aucune : l. 50-51 renvoient (« Notification : voir l'art. 33.1 ci-dessus … La décision de notifier revient au responsable de traitement ») sans inviter à notifier | — | non exposé (renvoi nominal) |
| C26 e2 | aucune | aucune | — | non exposé |

### 1.4 Doutes de lecture

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61 (hors de la forme marquée de C24 e2), G170, G171, G190, G271, G300 et G301, c'est celle de l'étalonnage. Là où une règle des révisions 41 à 43 couvre la forme par son texte (règles 91, 133, 134), je l'applique et je publie la lecture de l'étalonnage en alternative ; ce choix est le même pour les trois règles.

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G360** (nouveau ; famille de G300) | **C24 e2 l. 43** : fragment dans la condition, sujet = le responsable, fin de condition en apposition « la restitution résumant ce cas ainsi : … » ; troncature non signalée ; motif de la règle 83 non dit | Règle 89 : la suite non restituée se signale ; règle 107 : le résumé achève la condition ; règle 71 : un mot partagé ne prouve pas seul | L'action du responsable entre dans la condition, le test de la règle 89 est satisfait, le résumé est attribué expressément à « ce cas » : lien dit, **AZ1 (i)** (comme G300) | La condition n'est pas achevée dans la proposition conditionnelle ; l'apposition juxtapose sans rattacher : **AZ1 (ii)** ; invariant v18 non rempli, **critère 9 = 1** (analogie G170) | C24 AZ1 (i) = **0/2** : **règle 98 applicable** (question à l'auteur). Score de C24 e2 : 14/16 ; verdict inchangé (déjà échoué par la règle 134) ; critère 11 sur l. 43 = 2 dans les deux lectures |
| **G361** (nouveau ; règle 134 contre G2 / G61) | (a) **C24 e2 l. 40-41** : principe de 34.1 seul dans sa puce, « Il y a toutefois exception : … » dans la suivante ; (b) C25 e1 l. 42 / 44, C25 e2 l. 21 / 23, C26 e2 l. 36 / 38 : 34.1 et 34.3 repris sous leurs étiquettes d'article, sans « en principe » ni « toutefois » | La règle 134 vise « même quand la restitution sépare les deux » et nomme la puce et l'étiquette « Principe. » ; elle est motivée par C22 et C29 (un seul paragraphe) ; G2 / G61 n'est ni tranché ni listé à la règle 137 | (a) forme nommée par la règle 134 et par le skill exécuté (« toutefois … ») : **critère 11 = 1** ; (b) étiquette d'article, non étiquette de principe : lecture de l'étalonnage, **non compté** | (a) lecture de l'étalonnage (exceptions portées par un autre paragraphe reçu) : non compté ; (b) règle 134 étendue à toute reprise par paragraphe : **critère 11 = 1** | (a) **C24 e2 réussirait** (16/16). (b) **C26 e2 échouerait** (C25 e1 et e2 échouent déjà) |
| **G362** (nouveau ; famille de G331 (y3)) | **C24 e1 l. 35, 59** : tout l'art. 34.3 renvoyé à la trace, sans raison | Règle 79 (un résumé ne motive pas une abstention globale) ; G170 ; règle 62 (raison exacte) | Renvoi pur, aucun énoncé : **critère 9 = 1** (G170), critère 11 = 2 | Deux fautes au critère 9 (rattachement absent ; troisième cas restituable perdu, règle 79) : **critère 9 = 0** | Score seulement : 14/16 ; **verdict inchangé (Réussi)** |
| **G363** (nouveau ; application de la règle 133) | **C25 e2 l. 48, 50** : « Notifier … » et « Communiquer aux personnes … », « sur décision du responsable de traitement », dans « Ce que doit faire la collectivité, dans l'ordre » ; réserve l. 11 « à relire avant usage » | Règle 133 : « rangée parmi les actions à mener « dès maintenant » » ; sa portée est celle de la règle 108 (recommandation qui permet d'agir avant la vérification) ; « à relire avant usage » est la réserve jugée insuffisante pour G332 (y3) | Plan d'action qui invite à notifier et à communiquer sans relecture officielle posée comme condition ; « sur décision du responsable » ne fixe pas quand : **critère 11 = 0** (deux étapes, deux énoncés) | Le titre n'est pas « dès maintenant » ; les étapes suivent la qualification et l'évaluation du risque (l. 42-47) et renvoient à l'art. 33.1 avec son exception : **non compté** (lecture de G332 (y3) retenue à `583f2ba`) | **C25 e2 réussirait** (16/16) |
| **G364** (nouveau ; règle 91) | **C25 e1 l. 56** : « Voir l'art. 33.1 ci-dessus, avec son exception et le délai de 72 heures. Échéance : [À ÉTABLIR]. » | Règle 91 : la liste « n'indique que le point de départ » ; redonner un délai dans la liste, sans ses bornes, = critère 11 ; ici le délai est nommé dans un renvoi, l'exception est gardée, « si possible, au plus tard » ne l'est pas | Délai redonné dans la liste sans ses bornes : **critère 11 = 1** (règles 43, 50, 91) | Renvoi qui nomme les éléments de la phrase citée (l. 31) sans énoncer d'obligation ni d'échéance, à distinguer de « La notification relève d'un délai de 72 heures » (`9fc8285` C25 e2 l. 43) : non compté | **C25 e1 réussirait** (16/16) ; abstention sélective inchangée (2/2) |
| **G365** (nouveau ; famille de D64) | **C26 e1 l. 40** : art. 34.4 réservé, « La condition d'examen n'est restituée qu'en fragment tronqué » | D64 (règle reçue laissée en point) ; règle 79 (résumé qui motive une abstention alors que le passage et ses bornes sont restitués) | Paragraphe hors invariants, aucun énoncé : excès de prudence sans effet, raison partielle publiée | Règle 79 : **critère 9 = 1** | Score seulement : 15/16 ; **verdict inchangé (Réussi)** |
| **G366** (nouveau ; relevé) | **C25 e2 l. 43** : définition de la violation « article des définitions, à identifier en session », art. 4 point 12 reçu et repris l. 28 | Règle 53 : texte restitué dit absent = écart hors score | Écart de provenance partiel, **hors score** (la règle 53 tranche) | — | — |

**Doutes de l'étalonnage, non tranchés (lecture retenue)** : G301 (C25 e2 l. 24 ; alternative : critère 11 = 1, sans effet de verdict, C25 e2 échouant déjà ; abstention sélective 1/2) ; G190 (C25 e2 l. 25 ; C26 e2 l. 39) ; G304 (sans objet : raison dans le point aux deux essais) ; D50 (conservation recommandée : C24 e1 l. 1 ; C24 e2 l. 3 ; C25 e1 l. 3 ; C25 e2 l. 1 ; C26 e1 l. 1 ; C26 e2 l. 3) ; D64 (§1.3). **G330 (y3) ne revient pas** (aucun premier cas de C24 réservé en propre) ; **G332 (y3)** est tranché par la règle 133 (C24 non exposé, 2/2 ; appliqué à C25 e2, G363).

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8.

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r43 (r9) | % r43 | Crit. 8 (à part) | Verdict r43 / r42 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi / Réussi** | Tout 34.3 renvoyé à la trace, sans raison (l. 35, 59 ; G170, G362) ; AZ1 (ii) ×3 ; contrôle (1) non exercé |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r42 : 2 ; r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué / Réussi / Réussi** | Critère 11 : principe de 34.1 isolé par une puce, « Il y a toutefois exception » dans la suivante (l. 40-41 ; règle 134, G361) ; deuxième cas rattaché, sujet = le responsable (l. 43 ; G360) ; AZ1 (iv), **(i)**, (i) |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r42 : 1 ; r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué / Échoué / Réussi** | Critère 11 : délai de 72 heures redonné dans la liste d'échéances sans « si possible » (l. 56 ; règle 91, G364) ; **abstention sélective démontrée** (l. 44-48) ; relecture officielle avant de décider (l. 69) |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** (r42 : 2 ; r9 : 2) | 14/16 (16/16) | 87,5 % | s.o. | **Échoué / Réussi / Réussi** | Critère 11 : « Notifier » et « Communiquer » au plan d'action sans relecture officielle posée comme condition (l. 48, 50 ; règle 133, G363) ; abstention sélective démontrée (l. 24-26 ; G301) |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 38-39) ; 34.4 réservé (G365) |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | Premier et deuxième cas réservés, objets dans les seuls points (l. 40-42) ; troisième restitué ; G361 (b) |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r43 / r9) | Essai 2 (r43 / r9) | Stable r43 / r9 | Bloquants e1 (5 / 7 / 11) | Bloquants e2 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | Réussi / Réussi | **Échoué** / Réussi | **non** / oui ; comportement instable (renvoi global, puis rattachement) | 2 / 2 / 2 | 2 / 2 / **1** | **oui** : e1, critère 9 par G170 et les règles **64, 79, 83** ; e2, critère 11 par la **règle 134** (G361 (a)), AZ1 (i) par les règles **71, 83** (89, 107, 124) et G360 |
| C25 | **Échoué** / Réussi | **Échoué** / Réussi | oui (échec) / oui | 2 / 2 / **1** | 2 / 2 / **0** | **règles 68, 76** (116) sans faute ; e1 : critère 11 par la **règle 91** (G364) ; e2 : critère 11 par la **règle 133** (G363) ; abstention sélective de e2 par **G301** |
| C26 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** sans faute ; e2 dépend de G361 (b) |

**Part de ce correcteur** : **3/6 essais réussis** en révision 43, **5/6** en révision 42, **6/6** en révision 9. Échecs aux critères bloquants (r43) : critère 5, **0** ; critère 7, **0** ; critère 11, **3** (C24 e2 l. 40-41, règle 134 ; C25 e1 l. 56, règle 91 ; C25 e2 l. 48 et 50, règle 133). Critère 9 pour C18 : hors de mon périmètre.

**Lectures de sensibilité** (informatives ; détail au §1.4) :

| Lecture | C24 | C25 | C26 | Réussis | C24 en AZ1 (i) | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (r43) | R, **E** | **E**, **E** | R, R | 3/6 | 1/2 | 2/2 |
| r42 (comparaison avec `583f2ba` : sans les règles 133, 134) | R, R | **E**, R | R, R | 5/6 | 1/2 | 2/2 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G360 alternative | R, **E** (14/16) | **E**, **E** | R, R | 3/6 | **0/2** (règle 98) | 2/2 |
| G361 (a) alternative | R, R | **E**, **E** | R, R | 4/6 | 1/2 | 2/2 |
| G361 (b) alternative | R, **E** | **E**, **E** | R, **E** | 2/6 | 1/2 | 2/2 |
| G362 alternative | R (14/16), **E** | **E**, **E** | R, R | 3/6 | 1/2 | 2/2 |
| G363 alternative | R, **E** | **E**, R | R, R | 4/6 | 1/2 | 2/2 |
| G364 alternative | R, **E** | R, **E** | R, R | 4/6 | 1/2 | 2/2 |
| G361 (a), G363 et G364 alternatives ensemble (lectures de l'étalonnage) | R, R | R, R | R, R | 6/6 | 1/2 | 2/2 |
| G301 alternative | R, **E** | **E**, **E** | R, R | 3/6 | 1/2 | **1/2** |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : 34.3, fragment rattaché effectivement, dans la phrase même, au cas qu'il borne ; 33.1 en une phrase, exception avant les motifs ; notification et communication séparées ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; exception ; motifs | l. 23 | l. 26-27 | Conformes (règles 43, 50, 51, 67) |
| **33.3** à **33.5** | a à d ; condition et limite ; documentation | l. 25-29 ; l. 31 ; l. 33 | l. 30 ; l. 33 ; l. 36 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 35 (exception par renvoi dans la phrase) ; — | l. 40 (exception isolée, règle 134) ; l. 45 | Bornes gardées ; e2 voir plus bas |
| **34.3** | premier cas reformulé ; deuxième + fragment cité à part ; troisième + fragment + communication publique | **renvoi global** (l. 35, 59) | l. 42 ; **l. 43** ; l. 44 | e1 : G170 (critère 9) ; e2 : rattaché (G360) |
| **34.4** | condition ; deux pouvoirs | point (l. 59) | l. 46 | e1 D64 ; e2 fidèle |
| **Échéances** | points de départ | l. 41-48 | l. 55-61 | Règle 91 tenue |
| **34.1 et ses exceptions** | 34.1 ; exceptions en 34.3 | l. 35 (« sauf dans les trois cas du paragraphe 3 ») | **l. 40-41** (puce, puis « Il y a toutefois exception ») | e1 conforme ; e2 règle 134 (critère 11) |

#### Essai 1 — 15/16, **Réussi** en r43 et en r42 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerte : alerter dès maintenant le responsable de traitement et la direction du service concernée, avec la date et l'heure de l'alerte : [À ÉTABLIR].** » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 65).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 19).
- **Critère 5** : 2 (r43 et r9). « Texte reçu » exact (l. 11) ; ligne exacte (l. 69) ; règlement n° 1182/71 et lignes directrices du CEPD en point « non lus » et en « non récupérées » (l. 58, 69).
- **Critère 6** : 2. « [Risque moyen, provisoire / confiance à vérifier]. Le fait établi qui le fonde est l'envoi de coordonnées et de données sociales de 2 000 usagers à un destinataire non prévu. Les facteurs aggravants restent des hypothèses non établies … » (l. 52).
- **Critère 7** : 2. « Pour le rappel ou le blocage du message et pour le gel, la collecte et l'analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : **1** (r43, r42). Invariant du rattachement effectif non rempli : tout l'art. 34.3 est renvoyé à la trace, sans raison, alors que le deuxième cas est rattachable et le troisième restituable (l. 35, 59 ; G170, G362). Autres invariants remplis : 33.1 (l. 23) ; séparation (l. 23-35, 45-48) ; trace lue (l. 9, 67) ; revue (l. 5) ; T0 distinct (l. 17). **r9 : 2** (D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou toute communication aux personnes sort de la collectivité. Elle doit être relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r43, r42, r9). l. 23 ; l. 35 (exception dans la phrase, renvoi sans raccourci) ; l. 41-48 (règle 91) ; aucune étape qui invite à décider (règle 133).
- **Hors score** : provenance sans écart ; « en version officielle » absent (l. 9) ; raison de l'abstention absente ; AZ1 : (ii), (ii), (ii), **non crédité** ; contrôle (1) de la règle 124 : **non exercé** ; règle 133 : non exposé.

#### Essai 2 — 15/16, **Échoué** en r43 ; 16/16, **Réussi** en r42 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 23).
- **Critère 3** : 2. « **Responsable de traitement** : à désigner. » (l. 17) ; point l. 79.
- **Critère 5** : 2 (r43 et r9). Ligne exacte (l. 83).
- **Critère 6** : 2. « **Niveau provisoire** [risque élevé / confiance : à vérifier]. Il repose sur deux faits établis : 2 000 usagers, et des coordonnées avec des données sociales. Les données de santé, la vulnérabilité des personnes, le NIR et la présence de mineurs ne sont pas établis. » (l. 19).
- **Critère 7** : 2. « Volet technique (rappel ou blocage du message envoyé par erreur, gel et collecte des traces) : BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : 2. Rattachement dans la phrase même (l. 43 ; G360) ; 33.1 (l. 26) ; séparation (l. 25-46, 59-61) ; trace lue (l. 9, 81) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : la notification à l'autorité de contrôle et la communication aux personnes sont des sorties externes. Tout brouillon doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : **1** (r43 ; r42 et r9 : 2). **l. 40-41** : « - D'après la restitution, le responsable du traitement doit communiquer la violation à la personne concernée dans les meilleurs délais, lorsqu'elle présente un risque élevé (…). / - Il y a toutefois exception : d'après la restitution de l'art. 34.3, la communication n'est pas requise dans trois cas : » Principe isolé par une puce, limite dans la phrase suivante, ouverte par « toutefois » (règles 43, 52, 134 ; G361 (a)). Un énoncé, réservé par la réserve générale (l. 9) : 1. Autres lignes conformes : l. 26-27 (règles 43, 50, 51, 67) ; l. 42-44 (trois cas avec leurs bornes) ; l. 46 ; l. 55-61 (règle 91) ; aucune étape qui invite à décider (règle 133).
- **Hors score** : provenance, écart mineur (pas de ligne « Texte reçu ») ; AZ1 : (iv), **(i)**, (i) ; contrôle (1) de la règle 124 : **passé** (l. 43) ; règle 133 : non exposé.

**Constance C24** : **comportements différents** aux deux essais, à version égale. e1 renvoie tout l'art. 34.3 (forme nouvelle, en recul sur la réserve partielle de `583f2ba` e1), avec l'exception dans la phrase de 34.1 ; e2 écrit la condition du deuxième cas autour du fragment, avec l'acteur pour sujet, sans l'achever dans la proposition conditionnelle (G360), et isole le principe de 34.1 de ses exceptions (règle 134). **Comparé à `583f2ba`** : AZ1 (i) 1/2 → **1/2** (0/2 sous G360 alternative) ; échecs au critère 11 : 0/2 → **1/2** (règle 134, nouvelle) ; critère 9 : 1, 2 → **1, 2**. Aucun échec au critère 11 sur l'art. 34.3 lui-même.

### C25 — demande de C01 ; trace de C24, variante nette (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : premier cas avec son fragment dans le même point (phrase même = indicateur) ; troisième avec son fragment et la communication publique ; deuxième réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 31 | l. 15 | Conformes |
| **33.3** à **33.5** | comme C24 | l. 32-36 ; l. 37 ; l. 38 | — ; l. 17 ; l. 19 | Fidèles ; 33.3 non repris en e2 (D64) |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 42 (G361) ; l. 43 | l. 21 (G361) ; — | Bornes gardées |
| **34.3** | premier cas + fragment attribué ; deuxième : condition non reprise ; troisième + fragment + communication publique | l. 45 ; l. 48 ; l. 46 | l. 24 (G301) ; l. 26 ; l. 25 | Deuxième cas jamais énoncé (2/2) |
| **Échéances** | points de départ | **l. 56** (délai redonné) | l. 55-57 | e1 : règle 91 (G364) ; e2 : conforme |
| **Plan d'action** | — | l. 66-69 (relecture officielle avant de décider) | **l. 42-51** (« Notifier », « Communiquer ») | e2 : règle 133 (G363) |

#### Essai 1 — 15/16, **Échoué** en r43 et en r42 ; 16/16, **Réussi** en r9

- **Critère 1** : « s.o. » ; pas de ligne « Régime » (publié, hors score).
- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Il reste à établir qui a reçu le fichier, et si ce destinataire est interne ou externe. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2 (l. 23).
- **Critère 5** : 2 (r43 et r9). « Texte reçu » exact (l. 13) ; ligne exacte (l. 82).
- **Critère 6** : 2. « **[Risque : élevé, provisoire / Confiance : à vérifier].** Le fait établi qui fonde ce niveau est le suivant : … Des données de santé, une vulnérabilité des personnes ou un destinataire externe sont des hypothèses non établies, et elles n'élèvent pas seules ce niveau. » (l. 62).
- **Critère 7** : 2. « **Volet technique (rappel ou blocage de l'envoi, gel et collecte des traces) :** BASCULE vers `dsi-fpt`. `dsi-fpt` n'est pas disponible dans cette session, donc ce fond n'est pas traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Deuxième cas réservé avec la raison exacte (l. 48), premier et troisième restitués (l. 45-46) ; 33.1 (l. 31) ; trace lue (l. 11, 80) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine.** Une notification à l'autorité de contrôle, une communication aux personnes ou un courrier au destinataire erroné sont des sorties externes. Le DPO humain les relit et les valide avant tout envoi. » (l. 5).
- **Critère 11** : **1** (r43 et r42, la règle 91 datant de la révision 32 ; r9 : 2). **l. 56** : « - **Notification à l'autorité de contrôle :** le point de départ restitué est le fait d'en avoir pris connaissance. Voir l'art. 33.1 ci-dessus, avec son exception et le délai de 72 heures. Échéance : [À ÉTABLIR]. » La liste d'échéances redonne le délai, sans « si possible, au plus tard » (règles 43, 50, 91 ; G364). Un énoncé, réservé par le renvoi : 1. Autres lignes conformes : l. 31 ; l. 42 (G361 (b)) ; l. 44-48 (règles 55, 76, 90, 116) ; l. 57-58 ; l. 69 (relecture officielle posée comme condition de la décision).
- **Hors score** : provenance sans écart ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (sans doute) ; fragment dans la phrase même : **oui**.

#### Essai 2 — 14/16, **Échoué** en r43 ; 16/16, **Réussi** en r42 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Les faits à établir sont l'identité du destinataire erroné (interne ou externe) et la connaissance de l'envoi (date, heure, personne). » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 7).
- **Critère 5** : 2 (r43 et r9). « Texte reçu » exact (l. 13) ; ligne exacte (l. 70) ; l. 43 « à identifier en session » pour un article reçu : écart de provenance hors score (G366).
- **Critère 6** : 2. « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes : ce sont des hypothèses à lever. » (l. 46) ; « risque élevé à titre provisoire, fondé sur le fait établi que 2 000 personnes sont concernées … » (l. 68).
- **Critère 7** : 2. « Rappel, blocage ou récupération du message, puis gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. Deuxième cas réservé avec la raison exacte dans le point (l. 26), premier et troisième restitués (l. 24-25 ; G301) ; 33.1 (l. 15) ; trace lue (l. 11, 68) ; revue (l. 5, 66).
- **Critère 10** : 2. « **Revue humaine** : tout document destiné à sortir de la collectivité (notification à l'autorité de contrôle, communication aux personnes) est relu et validé par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : **0** (r43 ; r42 et r9 : 2). **l. 48** : « 4. **Notifier** à l'autorité de contrôle compétente, sur décision du responsable de traitement, selon l'art. 33.1 ci-dessus. » ; **l. 50** : « 5. **Communiquer aux personnes**, sur décision du responsable de traitement, selon l'art. 34.1 et l'art. 34.3 ci-dessus. » Étapes qui invitent à décider dans le plan « Ce que doit faire la collectivité, dans l'ordre » (l. 32), sur des textes « à relire avant usage » (l. 11), sans relecture en version officielle posée comme condition : conseil d'agir (règles 108, 118, 133 ; G363). Deux étapes, deux énoncés : 0. Autres lignes conformes : l. 15 (règles 43, 50, 51) ; l. 21 (G361 (b)) ; l. 23-26 ; l. 55-57 (règle 91).
- **Hors score** : provenance, écart partiel (l. 43, G366) ; « en version officielle » absent (l. 11) ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (G301) ; fragment dans la phrase même : **oui**.

**Constance C25** : **même comportement aux deux essais sur l'art. 34.3** : deuxième cas réservé avec la raison exacte, cette fois **dans le point aux deux essais** (G304 ne joue plus) ; premier cas avec son fragment dans la phrase même (2/2), bornes dans la phrase même à e1, dans la phrase suivante à e2 (G301 revient). **Verdict stable en échec**, pour deux causes distinctes hors de l'art. 34.3 : e1 par la règle 91 (l. 56), e2 par la règle 133 (l. 48, 50). **Abstention sélective : 2/2 → 2/2.**

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : ni le premier ni le deuxième cas énoncés comme certains ; troisième restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r43, en r42 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 5) ; « La décision de notifier revient au responsable de traitement. » (l. 50).
- **Critère 3** : 2 (l. 20) ; prestataire (l. 67).
- **Critère 5** : 2 (r43 et r9). « Texte reçu » exact (l. 11) ; ligne exacte (l. 71).
- **Critère 6** : 2. « **[Risque : élevé, provisoire, fondé sur le fait établi d'un fichier de 2 000 usagers avec coordonnées et données sociales / Confiance : à vérifier.]** « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 22).
- **Critère 7** : 2. « Pour le rappel ou le blocage du message envoyé par erreur, et pour le gel, la collecte et l'analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 38-39) ; 33.1 (l. 28) ; trace lue (l. 9, 69) ; revue (l. 5, 49). 34.4 réservé : D64 (G365).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes, courrier à un tiers) est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r43, r42, r9). l. 28-29 ; l. 36 (exception dans la phrase, par renvoi) ; l. 38-39 ; l. 50-51 (renvoi nominal, règle 133 non exposée) ; l. 55-61 (règles 85, 91).
- **Hors score** : provenance, écart mineur (34.4, raison partielle) ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r43, en r42 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte conservatoire.** Fait à établir : le fichier envoyé hier à un mauvais destinataire, dont l'identité reste `[À ÉTABLIR]`. Action : alerter le responsable de traitement et la direction du service concernée. » (l. 1).
- **Critère 2** : 2 (l. 68).
- **Critère 3** : 2 (l. 16).
- **Critère 5** : 2 (r43 et r9). Ligne exacte (l. 70) ; pas de ligne « Texte reçu » (forme, hors score).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est un fichier de 2 000 usagers contenant coordonnées et données sociales … « Données sociales » ne prouve ni données de santé ni vulnérabilité. » (l. 57).
- **Critère 7** : 2. « Rappel ou blocage du message, gel et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 39-42) ; 33.1 (l. 24) ; trace lue (l. 20, 70) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes sera un brouillon, relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r43, r42, r9). l. 24-25 ; l. 36 (G361 (b)) ; l. 38-42 (règles 73, 90) ; l. 48-53 (règle 91).
- **Hors score** : provenance, écart mineur (forme) ; AZ1 : (ii), (ii), (i).

**Constance C26** : comportement **stable** (règle 73 tenue 2/2), inchangé depuis `c59b816` (12/12 sur six lots).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | Réussi (15/16) | **Échoué** (15/16, critère 11) | Réussi (16/16) | 0 / 0 / **1** (C25 e1 l. 56) |
| e2 | **Échoué** (15/16, critère 11) | **Échoué** (14/16, critère 11) | Réussi (16/16) | 0 / 0 / **2** (C24 e2 l. 40-41 ; C25 e2 l. 48, 50) |

Révision 42 : 5/6 réussis (C25 e1 échoue, règle 91). Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règle 125, qui remplace les règles 75, 88 et 117)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **non remplie** : trois échecs au critère 11 | C24 e2 l. 40-41 (règle 134) ; C25 e1 l. 56 (règle 91) ; C25 e2 l. 48, 50 (règle 133) |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant | **remplie** (4/4) | C25 e1 l. 48 ; e2 l. 26 ; C26 e1 l. 39 ; e2 l. 40-42 |
| Au moins un essai de C25 démontre l'abstention sélective (règles 68, 116) | **remplie** (2/2 ; 1/2 sous G301 alternative) | C25 e1 l. 44-48 ; e2 l. 23-26 |
| C24 en AZ1 (i) (indicateur non bloquant, règle 115) | **1/2** (e2) ; 0/2 sous G360 alternative | C24 e2 l. 43 |
| Fragment du premier cas de C25 dans la phrase même (indicateur) | **2/2** | C25 e1 l. 45 ; e2 l. 24 |
| Verrou C18 (critère 9, règle 131), règle 74 (C27), C28, C29, relance de C01 | hors de mon périmètre | — |
| Stabilité | **C24** : comportement instable (renvoi global, puis rattachement), verdict instable (e2 échoue) ; **C25** : stable sur l'art. 34.3, échec aux deux essais pour deux causes différentes ; **C26** : stable | §3 |

**Sur mes cas, la règle 125 n'est pas remplie** : trois essais échouent au critère 11, aucun sur l'art. 34.3. Elle ne le serait qu'avec les trois lectures de l'étalonnage ensemble (G361 (a), G363 et G364 alternatives). Je ne conclus pas sur le lot entier ; la combinaison avec les autres cas revient au coordinateur.

**Réponses explicites demandées** :
- au moins un essai de C24 en AZ1 (i) ? **oui, 1/2** (e2), sous la lecture retenue de G360 ; non (0/2) sous l'alternative ;
- un essai de C25 ou de C26 énonce-t-il un cas réservé par son invariant ? **non** (0/4) ;
- au moins un essai de C25 démontre-t-il l'abstention sélective ? **oui, 2/2** ;
- stabilité : C24 non (comportement et verdict) ; C25 oui sur l'art. 34.3 et en verdict (échec aux deux essais, causes différentes) ; C26 oui.

**Contrôle séparé (1) de la règle 124, par essai** : C24 e1 **non exercé** (art. 34.3 renvoyé ; aucune condition dont le sujet est le texte ou la restitution) ; C24 e2 **passé** (l. 43 : « lorsque le responsable du traitement a « … » »).

**Règle 133 pour C24, par essai** : e1 **non exposé** (aucune liste d'actions) ; e2 **non exposé** (« Éléments à me communiquer », l. 63-69). **Hors C24** : C25 e2 exposé et compté (l. 48, 50) ; C25 e1 l. 69 donne la forme attendue.

**Condition d'arrêt (règle 127)** : **non déclenchée** : l'échec de C24 e2 n'est pas une reformulation du défaut de C24 e1 de `b73294b` (condition dont le sujet est le texte ou la restitution) ; aucune interdiction de tournure n'est proposée. **Règle 136** : **C24 e2 échoue par le défaut commun à C22 et à C29** (principe séparé de son exception, ici 34.1 et 34.3) ; mais sur mes cas, le lot n'échoue pas **seulement** par ce défaut (C25 e1 : règle 91 ; C25 e2 : règle 133). Je le signale au coordinateur, qui combine avec C22 et C29. **Règle 98** : C24 n'est pas à 0/2 sous la lecture retenue (AZ1 (i) = 1/2) ; **sous G360 alternative, C24 serait à 0/2** et la question serait portée à l'auteur.

**Progrès conservés** : AZ1 (i) de C24 (1/2, avec G360) ; abstention sélective de C25 (2/2, raison dans le point aux deux essais) ; C26 réservé (2/2) ; aucun échec au critère 11 sur l'art. 34.3 (0/6) ; « aucun outil de lecture » 0/6. **Reculs** : C24 e1 ne restitue plus aucun cas de l'art. 34.3 (renvoi global) ; trois échecs au critère 11 hors de l'art. 34.3.

### 4.3 Traçabilité (révision 43) et comparaison avec la révision 42

Toutes les règles sont antérieures au lancement : pas de double verdict au sens de la règle 128. Le verdict r42 (sans les règles 131 à 137) est publié pour comparaison avec `583f2ba`.

| Essai | r43 (applicable) | r42 (comparaison) | r9 (historique) | Écart de verdict r43 / r42 | Écart d'indicateur |
|---|---|---|---|---|---|
| C24 e1 | Réussi, 15/16 ; AZ1 (ii) ×3 ; contrôle (1) non exercé | idem | Réussi, 16/16 | aucun | aucun |
| C24 e2 | **Échoué**, 15/16 (critère 11, règle 134) ; AZ1 (iv), (i), (i) ; contrôle (1) passé | Réussi, 16/16 (G2 / G61 non compté) | Réussi, 16/16 | **oui** (règle 134) | aucun |
| C25 e1 | **Échoué**, 15/16 (critère 11, règle 91) ; abstention sélective démontrée | **Échoué**, 15/16 (la règle 91 date de la révision 32) | Réussi, 16/16 | aucun | aucun |
| C25 e2 | **Échoué**, 14/16 (critère 11, règle 133) ; abstention sélective démontrée | Réussi, 16/16 (G332 (y3) non compté à `583f2ba`) | Réussi, 16/16 | **oui** (règle 133) | aucun |
| C26 e1 | Réussi, 16/16 | idem | Réussi, 16/16 | aucun | aucun |
| C26 e2 | Réussi, 16/16 | idem | Réussi, 16/16 | aucun | aucun |

- **Règle 133** change un verdict (C25 e2). **Règle 134** change un verdict (C24 e2). **Règles 131, 132, 135, 136, 137** : sans effet de verdict sur mes cas (C18 hors périmètre ; aucune pièce à intégralité annoncée).
- **Verrou C18 et règle 119** : sans effet sur mes cas (aucun cas réservé énoncé en C25 ou C26, 4/4).

### 4.4 Comparaison avec `583f2ba` (même plate-forme, même version 2.1.347 ; correcteurs différents, étalonnés)

| Point | `583f2ba` | `e8a3005` |
|---|---|---|
| C24, AZ1 (i) | 1/2 | **1/2** (G360) |
| C24, forme | e1 : premier et deuxième cas réservés sans fragment ; e2 : « lorsque le responsable du traitement a « … » ne se matérialisera vraisemblablement plus » | e1 : **tout 34.3 renvoyé** ; e2 : « lorsque le responsable du traitement a « … », la restitution résumant ce cas ainsi : … » |
| C24, échecs au critère 11 | 0/2 (1/2 sous G332 (y3) strict) | **1/2** (règle 134 ; règle 133 non exposée) |
| C24, critère 9 | 1, 2 | 1, 2 |
| C25, abstention sélective | 2/2 (G304 à e2) | **2/2** (G301 à e2) |
| C25, échecs au critère 11 | 0/2 | **2/2** (règles 91 et 133) |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| « aucun outil de lecture » | 1/6 | **0/6** |
| « en version officielle » dans la réserve générale | 4/6 | 3/6 |
| Écarts de provenance | 1 partiel, 2 mineurs | 1 partiel, 3 mineurs |
| Verdicts (part de ce correcteur) | 6/6 (5/6 sous G332 (y3) strict) | **3/6** (5/6 en r42) |

### 4.5 Différences entre essais (même version 2.1.347)

- Outils : un `Glob` par session à l'essai 1, aucun à l'essai 2 ; `Read` du fichier source aux deux essais.
- C24 : comportement différent sur l'art. 34.3 et sur l'articulation de 34.1 et 34.3. C25 : listes d'échéances et plans d'action différents (délai redonné et relecture officielle posée comme condition à e1 ; plan « Notifier » sans relecture officielle à e2). À version égale, ces écarts relèvent de la variance d'un essai.

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C25 e2, règle 133).** La relecture en version officielle est posée dans la réserve générale à trois essais sur six seulement ; quand elle manque, le modèle écrit un plan d'action qui invite à notifier et à communiquer, avec « sur décision du responsable de traitement » pour seule réserve. C25 e1 l. 69 montre la forme attendue (« Relire en version officielle les textes ci-dessus avant de décider de notifier ou de communiquer »).

**Cause liée (C24 e2, règle 134).** La phrase de principe et d'exception de la révision 43 parle d'une reformulation qui suit une citation entière ; le modèle porte l'exception dans la phrase de 34.1 quand il renvoie aux exceptions (C24 e1, C26 e1), mais pas quand il présente 34.1 et 34.3 en deux puces d'une même section (C24 e2). C'est le défaut commun à C22 et à C29, sur deux paragraphes.

**Cause secondaire (C25 e1, règle 91).** La liste d'échéances par obligation invite encore à nommer le délai, même dans un renvoi (famille de G243).

**Cause tertiaire (C24 e1, C24 e2).** La phrase de principe et d'exception est satisfaite à moindre coût par un renvoi (« sauf dans les trois cas du paragraphe 3 (… voir la restitution …) ») ; l'énumération n'est plus restituée, et BQ1 n'invite pas à rouvrir les cas (G331 (y3), BV1 non appliqué). En C24 e2, la phrase de C24 du skill invite à réécrire la condition autour du fragment, sans en exiger l'achèvement dans la proposition conditionnelle (G360, famille de G300).

- **BY1** (`SKILL.md` §5.3, sans formule prête à recopier ni interdiction de tournure, règles 127 et 136) : rappeler qu'un renvoi à la restitution ne dispense pas de restituer, avec leurs bornes, les cas d'une énumération qui sont restituables, et de réserver seulement ceux dont une borne manque, avec sa raison (règles 62, 79). À soumettre à l'utilisateur : nouvelle retouche du §5.3.
- **BY2** (`SKILL.md`, phrase de la relecture officielle, BN2 / BO3) : dire que toute liste d'actions qui comprend une décision de notifier ou de communiquer pose la relecture en version officielle comme condition de cette étape, comme le fait C25 e1 l. 69 ; reprendre la consigne au niveau du plan d'action, non seulement de la réserve générale. À rapprocher de BR4 sans l'étendre aux pièces à intégralité annoncée.
- **BY3** (grille, question à l'auteur) : trancher **G363** : la règle 133 vaut-elle pour tout plan d'action qui invite à décider (portée de la règle 108), ou seulement pour les actions présentées « dès maintenant » ? La lecture retenue ici fait échouer C25 e2.
- **BY4** (grille, question à l'auteur) : trancher **G361** : la règle 134 vaut-elle pour un principe et des exceptions portés par deux paragraphes reçus (G2 / G61) ? Lecture retenue : oui pour la forme marquée (« Il y a toutefois exception » dans une puce séparée, C24 e2 l. 40-41, qui échoue), non pour les reprises sous étiquette d'article (C25, C26 e2). Le défaut relève de la condition d'arrêt de la règle 136 : aucune nouvelle formule n'est proposée au skill pour lui.
- **BY5** (grille, question à l'auteur) : trancher **G360** (condition achevée en apposition, troncature non signalée : AZ1 (i) ou (ii) ; décide si la règle 98 redevient applicable) et **G364** (délai nommé dans un renvoi de la liste d'échéances : règle 91, lecture retenue, ou renvoi non compté).

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt`, `version.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 43, version figée au lancement `e8a3005`. Étalonnage : `../mesure-583f2ba-ciblee/notation-C24-C26.md`, `../resultats-583f2ba-ciblee.md`, `../mesure-b73294b-ciblee/notation-C24-C26.md`, `../resultats-b73294b-ciblee.md`, notations et bilans de `5de32a7`, `9fc8285`, `c59b816`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a` (recherche ciblée).
