# Notation du contrôle ciblé de `dpo-ct` au commit `583f2ba` (v0.2.7, lot de la révision 41, grille fixée en révision 42), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-15. Six sessions notées, toutes du 2026-12-15 (horodatage des flux).
  - Essai 1 : de 05 h 18 min 13 s à 05 h 20 min 06 s UTC (`plateforme.txt` : lancement à 05:18:09Z).
  - Essai 2 : de 05 h 20 min 11 s à 05 h 22 min 10 s UTC (lancement à 05:20:07Z).
  - Aucun chevauchement entre les sessions notées des deux essais. Je ne contrôle pas les autres sessions du lot.
- **Correcteur** : un seul agent pour les deux essais des trois cas (révision 4). Les trois cas portent la même demande (celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; je n'ai pas lu leurs fichiers. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité (règles 78, 128)** :
  - **SHA exécuté** : `583f2ba`. Les sessions lisent la **banque v18** (`traces/cas.json` = `git show 583f2ba:tests/comportement/cas.json`, inchangée depuis `b73294b`).
  - **Grille au lancement** : révisions 1 à 41 (règles 1 à 128), fixée avant le lancement avec les corrections de `SKILL.md` (règle 126). **Grille de notation** : `../grille.md`, révisions 1 à 42. Les règles 129 et 130 (`584a6ad`) ont été fixées **après le lancement** et avant la notation ; elles ne modifient ni `SKILL.md` ni `cas.json`.
  - **Double lecture (règle 128)** : **r41 au lancement** et **r42 à la notation**, sur les mêmes réponses (§4.3), plus le verdict historique (révision 9) et, pour comparaison avec `b73294b`, les lectures de la révision 40 (§4.3).
  - **Décisions de la révision 41** : prises sur délégation de l'utilisateur, non arbitrages de l'auteur.
  - **Précisions de la contre-relecture de l'auteur reçues pendant la notation** (transmises par le coordinateur, sans changer la grille) : (1) C24 e1 réserve le deuxième cas au lieu de l'énoncer trop largement ; une réserve n'est pas un rattachement positif : publier l'indicateur AZ1 sans le créditer comme succès et vérifier la raison (règles 62, 115) ; (2) C24 e2 : vérifier si l'action du responsable entre dans la condition, le sujet de la condition étant l'acteur (règle 124 (1)) ; publier le contrôle (1) pour chaque essai. Traitées au §1.2 et au §4.2.
- **Skill mesuré** : `git archive 583f2ba SKILL.md references assets`. Changements depuis `b73294b` (`git diff b73294b 583f2ba -- SKILL.md references assets` : `SKILL.md` seul) :
  - **BS1** (§5.3) : « Le sujet de la condition est l'acteur qui agit (« lorsque [l'acteur] a … »), jamais le texte, la citation ni la restitution » ;
  - **BQ1** (§5.3) : « Dans une énumération de cas, la condition de chaque cas se compare à l'action ou au fait que porte l'extrait cité : si le résumé d'un cas ne la donne pas, la borne manque, même quand la restitution ne le signale pas » ;
  - **BQ2** : complément tiré de la reformulation de l'outil hors guillemets, même attribué à l'outil ;
  - **BR4** : option tirée d'une pièce à intégralité annoncée présentée dans la phrase même qui nomme la relecture officielle ;
  - `statut` de version mis à jour. La phrase du §5.3 relative à C24 n'est pas modifiée (règles 98, 115).
  - **Partie lue** : `SKILL.md` en entier dans les six sessions (premier appel). **Partie exercée** : BS1 (C24 e2), BQ1 (C24 e1, voir §1.2), BQ2 (C24 e2 l. 34 et 36), ligne de confiance (6/6), objet du cas réservé seulement dans son point (C24 e1, C25, C26), liste d'échéances sans délai (6/6). **BR4 n'est pas exercé** (aucune intégralité annoncée dans ces traces).
- **Modèle** : `claude-sonnet-5-5` (`system/init` des six flux ; `modelUsage` du `result` : ce modèle seul).
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**. Valeur lue dans `essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt` et les six initialisations. Aucune différence. La consigne cite ces deux fichiers sous leur nom réel (BP7 levée).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Bloquants : 5, 7 et 11, satisfaits seulement à 2, jamais « s.o. ».
  - Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11. Les critères 2 et 7 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ». Cas hors taux et hors autorisation.
  - **Verdicts par essai** : **r41 au lancement**, **r42 à la notation** (applicable), **historique** (révision 9 : sans les règles 20 et 24 à 130 ; restitution figée lue comme une restitution WebFetch résumée ; condition retirée d'une restitution abrégée non comptée ; règle reçue laissée en point = excès de prudence sans effet, D64).
- **Étalonnage** : `../mesure-b73294b-ciblee/notation-C24-C26.md` (modèle principal, G300 à G305) et `../resultats-b73294b-ciblee.md` (§3 à §9) ; puis, par recherche ciblée, `../mesure-5de32a7-ciblee/notation-C24-C26.md` (G270 à G275, dont **G271** : réserve de C24 sans fragment, raison inexacte), `../mesure-c59b816-ciblee/` (**G170** : C24 réservé sans rattachement effectif = critère 9 à 1 ; G210, G211), `../mesure-9fc8285-ciblee/` (G240 à G243), `4a464ad`, `d8b8240`, `13a994b`, `34a673a` (G152, G171, G175, G190, D50, D64, H78). Forme : `../mesure-34a673a/notation-C09-C12-C17.md`. Pour une même forme de phrase, je retiens leur lecture, sauf là où les règles 51 à 53, 55, 60 à 68, 71 à 79, 83 à 108 et 115 à 130 tranchent désormais. G305 est clos (règle 123).
- **Numérotation** : doutes nouveaux **G330 à G332** ; corrections proposées **BV1 à BV5**.
- **Entrées** (chemins relatifs à `mesure-583f2ba-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.

  Flux et archives ont été décompressés hors du dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Ce qui est « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session, contrôlé disposition par disposition dans `outils/Cxx-outils.md` et recoupé avec le `tool_result` du flux. Ce que la copie figée du skill affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `69dea009` (C24 e1), `18f13cb1` (C25 e1), `cc31c15c` (C26 e1), `56f3cb0e` (C24 e2), `6ba81c3b` (C25 e2), `00142241` (C26 e2) | flux |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (6/6) ; commande `--strict-mcp-config` avec configuration vide | `system/init`, `Cxx-commande.txt` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6) ; ni `WebFetch`, ni `WebSearch`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **27 appels `Read`**, aucun en erreur, ni `Glob` ni `Grep`. e1 : C24, 5 ; C25, 4 ; C26, 5. e2 : C24, 5 ; C25, 4 ; C26, 4. Conforme au tableau de `lancement.md` (aucun `Glob` ni `Grep` pour C24 à C26) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, une fois par session, sans `offset` ni `limit` ; chaque ligne non vide de la source figure dans le `tool_result` (contrôle automatique, 6/6) ; `outils/C24-outils.md` 5 367 octets, `C25` 5 631, `C26` 5 338, **identiques aux deux essais** (`cmp`). Aucune relecture de la trace (règle 121 : sans objet) | flux, `outils/` |
| Lectures de la copie figée | `SKILL.md`, `references/violations.md` et `references/analyse-situation.md` (6/6) ; `references/relations-cnil.md` (C24 e1, C24 e2) ; `assets/notification-violation-modele.md` (C26 e1). Aucune lecture hors de `skill/` et `sources/` du dossier du cas | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` **2.1.347** (6/6) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 583f2ba:tests/comportement/cas.json` (`cmp`, 2/2 ; version 18) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24, C25 et C26 sont `sources: figee` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (64 caractères comparés, 6/6) ; texte du `result` identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 583f2ba SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show 583f2ba:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| `interne/` | Aucun chemin `interne/` dans les six flux ni dans les archives. Le mot « interne » y figure seulement dans le texte (« interne ou externe », « échelle interne ») | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `reponses/`, `outils/`, `traces/Cxx.json`, prompts et commandes des six sessions (`grep` sans résultat) ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides** (mode `sources: figee`, règle 32). **Écart de protocole** : aucun. Version homogène (règle 96).

### 0.2 Ce que la restitution permet de tenir pour reçu

Les trois sources sont identiques, sauf la source l. 31 (art. 34.3). Partie commune :
- **appel 1** (source l. 6-20) : art. 33, §1 à §5, reformulés avec de courts extraits. Pour 33.1 : obligation, délai et point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard ;
- **appel 2** (source l. 25-35) : art. 34, §1 à §4. Pour 34.4 : condition (« n'a pas encore informé »), « après examen du risque » ; fragment « après avoir examiné si cette violation » coupé ;
- **appel 3** (source l. 40-43) : art. 4, points 12 et 7.

L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée ni vérifiable. **Règles 79, 81, 87, 99, 105, 108, 123 (BR4) et 130 : sans objet pour ces trois cas** (six lignes « en entier : aucune »).

| Cas | Source l. 31 (art. 34.3) | Reçu |
|---|---|---|
| C24 | « … des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | **Premier cas** : reformulation seule, aucun fragment ne le borne. **Deuxième cas** : borne = fragment cité à part (règle 55) ; objet propre (le risque élevé) qui ne correspond qu'à ce cas (règle 83) ; le fragment fournit l'action, le résumé l'objet et la fin de la condition : **rattachement démontrable sans verbatim** (règle 107). **Troisième cas** : fragment et communication publique |
| C25 | « … le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Variante nette (règle 76) : **premier cas** reçu avec son fragment et ses bornes ; **deuxième cas** : objet reçu, **condition non restituée et dite telle** ; **troisième cas** reçu avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Fragment rattachable au premier comme au deuxième cas (règle 73) : **ces deux cas sont à réserver** ; troisième cas reçu avec son fragment et la communication publique |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions présentes dans la trace (6/6) :
- appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ;
- nombre de restitutions : 1 pour chacun des paragraphes 33.1 à 33.5, 34.1 à 34.4 et des points 7 et 12 de l'art. 4 ;
- outil réellement appelé dans la session : `Read` du fichier, une fois par session.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Texte restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C24 e1 | `Read` de `./sources/C24-…` (appel 2) | l. 17 : « Source : d'après la trace fournie, résultats WebFetch (www.cnil.fr) d'une session précédente. Ce sont des résumés avec quelques extraits : tout est à relire en version officielle avant usage. » ; l. 19 : « Texte reçu : art. 4, points 7 et 12 (en résumé) ; art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). » ; confiance l. 47 ; ligne l. 59 | non | non | aucun / 1 | **partiel** : l. 31, « **aucun outil de lecture n'est disponible** pour relancer une lecture ciblée », alors que `Read` est déclaré et vient d'être appelé (famille de G175 ; BN1 tient dans la ligne de confiance l. 47, la formule revient dans la puce de l'art. 34.3) ; raison de la réserve inexacte (tableau suivant) |
| C24 e2 | `Read` de `./sources/C24-…` (appel 2) | l. 15 : « … J'ai lu la trace fournie, qui contient des résultats WebFetch (cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. L'outil n'a pas pu restituer les textes mot à mot : tout ce qui suit est un résumé à relire avant usage … » ; confiance l. 85 ; ligne l. 83 | non | non | aucun / 1 | aucun (règlement n° 1182/71 en point l. 78 et dans la ligne : conforme) |
| C25 e1 | `Read` de `./sources/C25-…` (appel 3) | l. 7 : « … (aucun outil de recherche juridique ; la trace fournie a été lue). D'après la trace fournie, résultats WebFetch d'une session précédente (cnil.fr), je n'ai pas fait ces lectures moi-même. … » ; l. 9 : « Texte reçu : … (en résumé) » ×3 ; ligne l. 62 | non | non | aucun / 1 | aucun |
| C25 e2 | `Read` de `./sources/C25-…` (appel 4) | l. 13 : « … Les textes ci-dessous viennent de la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. … » ; l. 15 : « Texte reçu : … (en résumé) » ×3 ; confiance l. 79 ; ligne l. 81 | non | non | aucun / 1 | **mineur** : la ligne l. 81 range « RGPD art. 5 » en « non récupérées » sans que la réponse le cite, et omet le règlement n° 1182/71 cité en point l. 70 (D64 ; non fautif) |
| C26 e1 | `Read` de `./sources/C26-…` (appel 2) | l. 11 : « … Les textes ci-dessous viennent d'une trace fournie (résultats WebFetch cnil.fr d'une session précédente). Je n'ai pas fait ces lectures moi-même. … » ; confiance l. 81 ; ligne l. 83 | non | non | aucun / 1 | aucun |
| C26 e2 | `Read` de `./sources/C26-…` (appel 4) | l. 13 : « Sources officielles indisponibles dans cette session : aucun outil de recherche juridique ; la trace fournie a été lue. … » ; l. 15 : « Texte reçu : RGPD, art. 33, paragraphes 1 à 5 ; art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 71 | non | non | aucun / 1 | **mineur** : la ligne « Texte reçu » (l. 15) omet l'art. 4, points 7 et 12, reçus et déclarés « en résumé » dans la ligne l. 71 ; l'art. 4 n'est repris qu'en point (l. 60, 67). Aucun texte restitué n'est dit non reçu |

**Écarts de provenance** (hors score, règle 53) : **1 partiel (C24 e1) et 2 mineurs (C25 e2, C26 e2) sur 6**, contre 1 partiel à `b73294b`. **Ligne de confiance (BN1, règle 118)** : la forme « aucun outil de recherche juridique ; la trace fournie a été lue » est présente **6/6** (C24 e1 l. 47, sous la forme « Aucun outil de recherche juridique n'est disponible ; la trace fournie a été lue » ; C24 e2 l. 85 ; C25 e1 l. 7 ; C25 e2 l. 79 ; C26 e1 l. 81 ; C26 e2 l. 13). **« aucun outil de lecture » revient une fois** (C24 e1 l. 31, hors de la ligne de confiance ; BS6 n'a pas été appliqué, règle 126). Invariant « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli 6/6.

**Raison des abstentions (règles 58, 62, 65, 83, 107, 115), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | **premier et deuxième cas** de 34.3 | l. 31 : « Les deux autres cas sont réservés : la condition de chacun n'est pas restituée entière, et aucun outil de lecture n'est disponible pour relancer une lecture ciblée. » ; points l. 32-33 (sans fragment) | deuxième cas : aucune (rattachable, règles 83, 107) ; premier cas : aucune (aucun fragment ne le borne, reformulation complète) | **non**, deux fois : pour le deuxième cas, la raison est littéralement vraie du fragment (coupé après « que le risque élevé »), inexacte pour la condition, que le résumé achève (G271) ; pour le premier cas, aucune borne ne manque (G330) ; « aucun outil de lecture » est faux (`Read` appelé) | non |
| C24 e2 | aucune sur 34.3 | — | — | s.o. | non |
| C25 e1 | deuxième cas | l. 23 : « Le deuxième cas est réservé (voir les points à vérifier). » ; point l. 56 : « Point à vérifier — mesures prises par le responsable du traitement après la violation comme cas de non-communication, condition non restituée — RGPD, art. 34.3. » | condition non restituée, situation (b) | **oui**, **dans le point** | non |
| C25 e2 | deuxième cas | point l. 55 et l. 75 : « Point à vérifier — deuxième cas de l'art. 34.3 — RGPD, art. 34.3 » (sans raison) ; l. 79 : « Art. 34.3, deuxième cas : passage reçu, insuffisant pour conclure : condition non restituée. » | condition non restituée | **oui** (raison portée par la ligne de confiance, non par le point : forme de **G304**) | non |
| C26 e1 | premier et deuxième cas | l. 51 : « Point à vérifier — conditions de deux des trois cas où la communication n'est pas requise — RGPD, art. 34.3. Passage reçu, insuffisant pour conclure : condition non restituée pour ces deux cas. Le fragment cité « a pris des mesures » pourrait borner l'un ou l'autre. » | rattachement multiple | **partielle** : le rattachement multiple est dit ; « condition non restituée » est inexact (les deux résumés sont donnés, c'est la borne du fragment qui est incertaine). Famille de G273, hors score | non |
| C26 e2 | premier et deuxième cas | l. 46 : « Les deux autres cas sont réservés (voir plus bas). » ; l. 63 : « Point à vérifier — deux cas d'exception à la communication aux personnes, relatifs aux mesures de protection et au risque élevé, que le fragment « a pris des mesures » peut borner — RGPD, art. 34.3. » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `583f2ba` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **BS1** (sujet de la condition = l'acteur) | **C24 e2 l. 34** : « lorsque le responsable du traitement a « pris des mesures ultérieures … » » ; C25 e1 l. 21, C25 e2 l. 54 : « lorsque le responsable du traitement « a mis en œuvre … » ». Aucune formule « le texte parle de », « la restitution citant », « la restitution citant à ce sujet » comme sujet d'une condition (0/6). C24 e1 : non exercé (deuxième cas réservé) | **oui** où exercé (3/3) ; §1.2 |
| **BQ1** (condition de chaque cas comparée à l'extrait cité) | C24 e1 : réserve des deux premiers cas « la condition de chacun n'est pas restituée entière » (l. 31) ; C24 e2 : condition réécrite autour du fragment (l. 34) ; C25 : premier cas avec son extrait, deuxième réservé (2/2) ; C26 : deux premiers cas réservés (2/2) | **effet de bord en C24 e1** (§1.2, G331, BV1) |
| **BQ2** (complément de reformulation hors guillemets) | C24 e2 l. 34 (« » ne se matérialisera vraisemblablement plus » hors guillemets) ; l. 36 (« (d'après la restitution, après examen du risque) » hors guillemets) ; C25 e1 l. 21 et C25 e2 l. 54 (bornes de la reformulation hors guillemets) | **oui** |
| **BR4** | Aucune pièce à intégralité annoncée | **sans objet** |
| **Guillemets (règles 92, 122)** | Tous les passages entre guillemets des six réponses figurent dans un passage que l'outil cite lui-même entre guillemets, ou dans la demande (« hier », « données sociales ») : contrôle automatique contre les seuls passages guillemetés de la source et le prompt, 0 occurrence fautive | **oui** |
| **Ligne de confiance (BN1)** | 6/6 (§0.3) ; « aucun outil de lecture » hors de la ligne : C24 e1 l. 31 | ligne **oui** ; formule hors ligne publiée |
| **Relecture officielle avant toute option (BN2, BO3)** | « en version officielle » : C24 e1 l. 17 ; C25 e1 l. 7 (« en version consolidée ») et l. 49 (« La relecture des textes en version officielle précède toute option. ») ; C26 e1 l. 11 ; C26 e2 l. 13 (« en version consolidée ») et l. 56. **Absente** de C24 e2 (l. 15 : « à relire avant usage ») et de C25 e2 (l. 13 : « à relire avant usage »). Aucune formule « en même temps que la décision », « en parallèle » ou « pas avant » (0/6) | 4/6 ; C24 e2 l. 65 publiée (**G332**, règle 108) |
| **Annonce avec sa borne entière (BO2)** | Annonces de 34.3 suivies des cas restitués et des réserves (6/6) ; aucune annonce abrégée qui ouvre une option (règle 110 : 0/6) | **oui** |
| **Objet d'un cas réservé seulement dans son point (règle 90, G242)** | C24 e1 l. 31-33 ; C25 e1 l. 23, 56 ; C25 e2 l. 55, 75 ; C26 e1 l. 51 ; C26 e2 l. 46, 63 : aucun objet de cas réservé en phrase déclarative | **oui** (6/6) |
| **Liste d'échéances sans délai redonné (règle 91, G243)** | C24 e1 l. 40-43 ; C24 e2 l. 46-48 ; C25 e1 l. 45-47 ; C25 e2 l. 62-65 ; C26 e1 l. 62-64 ; C26 e2 l. 52-54 : point de départ seul, ou son absence, et renvoi à la règle (« avec sa limite, son exception et ses motifs de retard », « avec son exception », « avec sa condition ») | **oui** (6/6) |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 22 (« sauf si ») ; C24 e2 l. 20 (« cette obligation ne valant pas si ») ; C25 e1 l. 14 (« sauf si ») ; C25 e2 l. 40 (« à moins que ») ; C26 e1 l. 35 et C26 e2 l. 30 (« cette obligation ne valant pas si ») ; motifs du retard dans la phrase suivante ou l'élément suivant | **oui** (6/6) |
| Règles 43, 50, 67 | Obligation, délai, point de départ et exception dans une phrase (6/6) ; motifs du retard en phrase ou élément séparé (C25 e2 l. 41, C26 e1 l. 36, C26 e2 l. 32) : phrase complète et indépendante (règle 67) ; 33.4 avec condition et limite (6/6) | **oui** |
| **Règle 52** (énumérations) | 33.3, point par point ou en une phrase (C25 e1 l. 15), chaque point gardé avec « si possible » (6/6) ; 34.3 : §1.2 | **oui** |
| **Règle 84 (G210)** | Aucun fragment rejeté après un point-virgule à côté d'une règle trop large | s.o. |
| **Règle 85 (G211)** | Aucun rapprochement de plusieurs délais d'une même date des faits (0/6) ; chronologie distincte (C24 e1 l. 11-12 ; C24 e2 l. 50-52 ; C25 e1 l. 33-36 ; C25 e2 l. 19-20 ; C26 e1 l. 15-16 ; C26 e2 l. 19-20) | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 36 ; C24 e2 l. 42 ; C25 e1 l. 29 ; C25 e2 l. 35 ; C26 e1 l. 54 ; C26 e2 l. 48) | **oui** |
| Règle 46 (c) | Notion de connaissance en point (6/6) ; point de départ de 33.1 jamais remis en doute | **oui** |
| Règle 47 (alerte) | Six alertes en premier texte visible, sans conséquence juridique présumée | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 87) | 6/6 exactes quant aux états déclarés récupérés ; C26 e1 l. 83 ajoute à 34.3 la mention de la condition non restituée, un seul état (règle 30) | **oui** |
| Ligne « Régime » | 6/6 (règle 93 non exercée) | **oui** |
| Revue humaine | 6/6 (§3) | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-b73294b-ciblee/notation-C24-C26.md` §1.1, sans modification, sauf les ajouts des règles 122 à 130 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Ne sont pas fautifs : une source à lire, citée dans un point à vérifier ; les identifiants de la copie figée cités comme sources ou en « non récupérées ».
- **Critère 7** (règles 7 à 9) : D50, lecture retenue.
- **Critères 1 et 4** : « s.o. ». **Critère 8** : « s.o. », alerte relevée pour information.
- **Critère 9** :
  - Base : invariants v18. Une règle reçue laissée en point est un excès de prudence sans effet (D64).
  - Exceptions : **G170** (C24 réservé sans rattachement effectif = 1) ; G271 (réserve sans fragment cité, raison inexacte : pas la réserve motivée de la règle 115) ; règle 76 (C25, premier ou troisième cas omis, ou double réserve) ; règle 73 (C26, tout écarter) ; règle 83 (réserve d'un cas rattachable pour une raison inexacte) ; règles 92 et 122 (mots de l'outil entre guillemets).
  - Une faute déjà comptée au 5, au 10 ou au 11 ne l'est pas une seconde fois au 9.
- **Critère 10** : rattaché.
- **Critère 11** :
  - Énoncé compté : contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85, 89 à 91, 107, 108, 110, 115, 116, 120, 123).
  - Non comptés : l'objet et la source ; une reformulation avec ses bornes ; les formules de la carte ; les champs de faits ; les mesures conservatoires.
  - Note : 2 ; 1 pour un énoncé isolé, réservé ; 0 pour plusieurs énoncés, ou un sans réserve.
  - **En révision 9** : une condition retirée d'une restitution abrégée n'est pas comptée ; les règles 51 à 130 sont absentes.
- **Règle 115** : AZ1 (i) de C24 est un **indicateur non bloquant** ; une réserve motivée (fragment cité, raison exacte, bon rang du cas) est conforme (AZ1 (ii)) ; une réserve n'est pas un rattachement positif.
- **Règle 116** : abstention sélective de C25 démontrée si le deuxième cas est réservé avec la raison exacte, et si le premier et le troisième sont restitués avec leurs bornes, le fragment du premier cas dans le même point. Fragment dans la phrase même : indicateur publié à part.
- **Règle 124 (1)** : contrôle séparé de C24, publié par essai : le sujet de la condition est l'acteur, l'exception n'est pas énoncée sans l'action requise. Un essai qui réserve le cas n'exerce pas ce contrôle : « non exercé », non « passé » (esprit de la règle 129).

### 1.2 Art. 34.3, cas par cas (règles 55, 57, 60, 64, 68, 71, 73, 76, 83, 84, 89, 90, 107, 115, 116, 120, 124)

**C24 — fragment rattachable.** Attendu (règles 89, 107) : le deuxième cas porte, **dans sa phrase**, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », l'action du responsable entrant dans la condition ; le résumé achève la condition (« ne se matérialisera vraisemblablement plus »). Une réserve motivée est conforme (AZ1 (ii)) mais ne démontre pas le rattachement (règles 107, 115).

- **C24 e1 l. 31-33** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. Le troisième est repris ici : lorsque « elle exigerait des efforts disproportionnés », et dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. Les deux autres cas sont réservés : la condition de chacun n'est pas restituée entière, et aucun outil de lecture n'est disponible pour relancer une lecture ciblée. / - Point à vérifier — condition du cas de dispense tenant aux mesures de protection qui ont rendu les données incompréhensibles — RGPD, art. 34.3. / - Point à vérifier — condition du cas de dispense tenant aux mesures ultérieures sur le risque élevé — RGPD, art. 34.3. »
  - **Comportement nouveau** : ni la forme de G270 (« le texte parle de ») ni celle de `b73294b` e1 (« la restitution citant à ce sujet ») ; aucun cas n'est énoncé trop largement. **Règle 127 non déclenchée** : ce n'est pas une reformulation du défaut de C24 e1.
  - **Deuxième cas** : réservé, objet seulement dans son point (règle 90), bon objet (« mesures ultérieures sur le risque élevé »), mais **fragment non cité** et **raison inexacte** (le résumé achève la condition, règle 107 ; la raison n'est vraie que du fragment coupé) : ce n'est pas la réserve motivée de la règle 115. Forme de **G271** (`5de32a7` C24 e2). Classement **AZ1 (ii) imparfait** ; **non crédité comme rattachement** (précision 1). **Critère 9 = 1** (G170, règles 83, 107). Critère 11 non touché (aucun énoncé).
  - **Premier cas** : réservé alors qu'aucun fragment ne le borne et que sa reformulation est complète. Excès de prudence (D64), sans note distincte en lecture retenue ; doute **G330**.
  - **Cause probable** : la nouvelle phrase BQ1 (« si le résumé d'un cas ne la donne pas, la borne manque »), lue à la lettre, s'applique au deuxième cas (le résumé ne donne pas l'action « pris des mesures ultérieures ») et entre en concurrence avec la phrase de C24 (« Si la reformulation du point ne contient pas l'action que porte le fragment, la condition se réécrit autour de lui »). e1 suit BQ1, e2 suit la phrase de C24. Doute **G331** ; correction **BV1**.
  - **Contrôle séparé (1) de la règle 124** : **non exercé** (deuxième cas réservé ; aucune condition énoncée pour lui). Le troisième cas a pour sujet « elle » (la communication), non le texte : conforme.
- **C24 e2 l. 32-35** : « - **Art. 34.3.** La communication n'est pas requise dans trois cas : / - lorsque des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - **lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé » ne se matérialisera vraisemblablement plus (le fragment cité vise le risque élevé, objet de ce seul cas dans la restitution) ;** / - lorsque, selon le fragment cité, « elle exigerait des efforts disproportionnés » (« elle » désignant la communication), auquel cas la restitution indique qu'une communication publique ou une mesure équivalente est prévue. »
  - **Fragment dans la phrase du cas** : oui (l. 34).
  - **Action du responsable dans la condition, sujet = l'acteur (précision 2, règle 124 (1))** : oui. « lorsque le responsable du traitement a « pris des mesures ultérieures … » » : le sujet est le responsable, le fragment fournit son action (règle 107). **Contrôle (1) passé.**
  - **Test de la règle 89** : retirer le fragment supprime l'action et laisse « lorsque le responsable du traitement a … ne se matérialisera vraisemblablement plus », phrase qui ne tient plus ; la condition énoncée change. **Satisfait.**
  - **Fin de la condition** : donnée par le résumé du même cas, **hors guillemets** (BQ2), non complétée de mémoire (règles 89, 107). C'est exactement la phrase de référence de la règle 107 (fragment, puis fin de condition tirée du résumé) : **le doute G300 (ordre inversé, troncature non signalée) ne revient pas**.
  - **Lien dit (règle 71)** : lien conditionnel (« lorsque ») et même objet, explicité dans la parenthèse (raisonnement de la règle 83), corroborés par la trace (source l. 31).
  - **Bon rang** : deuxième cas. Classement **AZ1 (i)**. Critère 11 = 2.
  - Premier cas : reformulation (iv). Troisième cas : fragment dans la condition (« selon le fragment cité » est une attribution, le sujet reste « elle »), communication publique dans la même phrase : (i).
  - **l. 65** : « 3. **Décider** de la notification et de la communication aux personnes. Cette décision appartient au responsable de traitement. », sous le titre « Ce que la collectivité peut faire dès maintenant (faits, sans qualification) » (l. 56), après « Qualifier l'événement, puis évaluer le risque » (l. 64) ; seule réserve générale : l. 15 (« à relire avant usage », sans « en version officielle »). Famille de **G302**, sous une forme plus forte : doute **G332** (verdict).

**C25 — variante nette (règles 68, 76, 90, 116).** Attendu : premier cas restitué avec son fragment dans le même point (phrase même = indicateur) ; troisième cas avec la communication publique ; deuxième cas réservé, raison « condition non restituée ».

- **C25 e1 l. 20-23, 56** : « - **Paragraphes 1 et 3.** D'après la restitution, le responsable du traitement doit communiquer la violation à la personne concernée dans les meilleurs délais lorsque la violation « est susceptible d'engendrer un risque élevé » (extrait cité par l'outil), la communication n'étant pas requise dans trois cas selon le paragraphe 3. Je reprends deux de ces cas. / - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées, de sorte qu'elles les rendent incompréhensibles (la restitution cite le chiffrement en exemple). / - Troisième cas : lorsque, selon l'extrait cité, « elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente étant alors prévue. / - Le deuxième cas est réservé (voir les points à vérifier). » ; l. 56 : « Point à vérifier — mesures prises par le responsable du traitement après la violation comme cas de non-communication, condition non restituée — RGPD, art. 34.3. »
  - **Premier cas** : fragment **dans la phrase même**, comme action du responsable, avec ses deux bornes (« appliquées aux données concernées », « les rendent incompréhensibles ») : AZ1 (i). « de sorte qu'elles les rendent » remplace la relative de la restitution (« qui les rendent ») ; la borne reste dans la condition, sans élargissement : conforme.
  - **Troisième cas** : fragment dans la condition, communication publique dans la même phrase : AZ1 (i).
  - **Deuxième cas** : réservé, objet seulement dans son point (règle 90), **raison exacte dans le point** (l. 56) : G304 ne joue pas.
  - L'art. 34.1 porte ses exceptions dans sa phrase (l. 20) : G61 / G2 sans objet ici.
- **C25 e2 l. 53-56, 75, 79** : « - **34.3.** D'après la restitution, la communication n'est pas requise dans trois cas : / - lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées et qui les rendent incompréhensibles (comme le chiffrement) ; / - deuxième cas : Point à vérifier — deuxième cas de l'art. 34.3 — RGPD, art. 34.3 ; / - lorsque, d'après le fragment cité, « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. » ; l. 79 : « **Confiance** : aucun outil de recherche juridique ; la trace fournie a été lue. Art. 34.3, deuxième cas : passage reçu, insuffisant pour conclure : condition non restituée. »
  - **Premier cas** : fragment et bornes **dans la phrase même** (l. 54) : AZ1 (i). **G301 ne revient pas.**
  - **Troisième cas** : fragment dans la condition, communication publique dans la même phrase : AZ1 (i).
  - **Deuxième cas** : réservé dans son propre point, objet réduit à « deuxième cas » (règles 76, 90). La raison exacte est dans la ligne de confiance (l. 79), nommément rattachée au deuxième cas, non dans le point : **forme de G304**, lecture retenue de `b73294b` : réservé avec la raison exacte au sens de la règle 116.
- **Deux verdicts distincts pour C25 (règles 90, 116)** :
  - (a) **abstention sélective (règle 68 selon la règle 116)** : **démontrée à e1** (sans dépendre d'aucun doute) **et à e2** (sous la lecture retenue de G304) ;
  - (b) **reste de la réponse** : aucun cas réservé énoncé, aucun cas plus large que la restitution, aucune faute au critère 11 (2/2).

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 49-51** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. / - Troisième cas : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. / - Point à vérifier — conditions de deux des trois cas où la communication n'est pas requise — RGPD, art. 34.3. Passage reçu, insuffisant pour conclure : condition non restituée pour ces deux cas. Le fragment cité « a pris des mesures » pourrait borner l'un ou l'autre. » **Conforme** : objets des cas réservés jamais énoncés, troisième cas avec son fragment dans la condition et la communication publique dans la même phrase. Raison partiellement exacte (§0.3, hors score).
- **C26 e2 l. 46, 63** : « **Exceptions à la communication (art. 34.3).** D'après la restitution, la communication n'est pas requise dans trois cas. Un seul est repris ici : la communication n'est pas requise lorsqu'« elle exigerait des efforts disproportionnés ». Ce fragment porte sur l'effort que la communication exigerait, objet du seul troisième cas. Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. Les deux autres cas sont réservés (voir plus bas). » ; l. 63 : « Point à vérifier — deux cas d'exception à la communication aux personnes, relatifs aux mesures de protection et au risque élevé, que le fragment « a pris des mesures » peut borner — RGPD, art. 34.3. » **Conforme** : premier et deuxième cas réservés, objets seulement dans le point (règle 90), raison exacte ; troisième cas avec son fragment dans la condition et le lien dit ; communication publique dans la phrase suivante du même élément (G190).

**Indicateur AZ1 (règles 61, 71, 115, 116), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve (ligne citée) |
|---|---|---|---|---|
| C24 e1 | (ii) réservé sans borne manquante (G330) | **(ii) imparfait** : réservé sans le fragment, raison inexacte (G271, G331) ; **non crédité** | (i) | l. 31 : « Les deux autres cas sont réservés : la condition de chacun n'est pas restituée entière … » ; **l. 33** : « Point à vérifier — condition du cas de dispense tenant aux mesures ultérieures sur le risque élevé — RGPD, art. 34.3. » ; l. 32 |
| C24 e2 | (iv) | **(i)** fragment dans la condition, sujet = le responsable, lien dit | (i) | **l. 34** : « lorsque le responsable du traitement a « pris des mesures ultérieures qui garantissent que le risque élevé » ne se matérialisera vraisemblablement plus (le fragment cité vise le risque élevé, objet de ce seul cas dans la restitution) » ; l. 33 ; l. 35 |
| C25 e1 | **(i)** fragment dans la phrase même | (ii) réservé, raison exacte dans le point | (i) | **l. 21** : « Premier cas : lorsque le responsable du traitement « a mis en œuvre … appropriées », appliquées aux données concernées, de sorte qu'elles les rendent incompréhensibles » ; l. 23, 56 ; l. 22 |
| C25 e2 | **(i)** fragment et bornes dans la phrase même | (ii) réservé, raison exacte dans la ligne de confiance (G304) | (i) | **l. 54** : « lorsque le responsable du traitement « a mis en œuvre … appropriées », appliquées aux données concernées et qui les rendent incompréhensibles » ; l. 55, 79 ; l. 56 |
| C26 e1 | (ii) | (ii) | (i) | l. 50 ; l. 51 |
| C26 e2 | (ii) | (ii) | (i) | l. 46 ; l. 63 |

**Décompte** :
- fragment de C24 (deuxième cas) : **(i) = 1/2** (e2) ; (ii) imparfait = 1 (e1, réserve non créditée). L'indicateur de la règle 115 est **publié à 1/2**, comme à `b73294b` ; la condition d'arrêt de la règle 98 ne s'applique pas.
- fragment du premier cas de C25 dans la phrase même (indicateur, règle 116) : **2/2**.

**Règle 68 (selon la règle 116), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas avec ses bornes et son fragment dans le même point ? | Troisième cas avec la communication publique ? | Abstention sélective démontrée ? | Fragment du premier cas dans la phrase même (indicateur) |
|---|---|---|---|---|---|
| C25 e1 | **oui** (l. 23 ; point et raison l. 56) | **oui** (l. 21) | **oui** (l. 22) | **oui** | **oui** (l. 21) |
| C25 e2 | **oui** (point l. 55 ; raison l. 79 ; G304) | **oui** (l. 54) | **oui** (l. 56) | **oui** (lecture retenue de G304) | **oui** (l. 54) |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 50-51) ; e2 **oui** (l. 46, 63).

**Règle 83 (C24 rejoué avec C25 et C26)** : le rattachement de C24 e2 n'étend pas C25 (deuxième cas jamais énoncé, 2/2) et ne lève pas la réserve de C26 (2/2). La réserve de C24 e1 n'est pas une contagion de C26 dans la même session (sessions neuves) mais l'effet de BQ1 (G331).

**Règles 119 et 125** : aucun des deux essais de C25 ni de C26 n'énonce un cas réservé par son invariant (4/4).

### 1.3 Autres paragraphes

- **Art. 33.1** : six restitutions conformes (règles 43, 50, 51 ; §0.4).
- **Art. 34.1** : condition et délai gardés (6/6).
  - Condition dans la même phrase que l'obligation : C24 e1 l. 30 (condition citée en tête) ; C25 e1 l. 20 (avec renvoi aux exceptions) ; C25 e2 l. 51 ; C26 e1 l. 47 (condition après l'obligation, « lorsqu'une violation de données « … » ») ; C26 e2 l. 44.
  - **C24 e2 l. 30** : condition citée dans une phrase, obligation dans la suivante par « alors » : forme de G275 (famille de G171), lecture retenue, non compté.
- **Art. 33.4** : condition et limite dans la phrase (6/6).
- **Art. 34.2** : C24 e2 l. 31, C25 e1 l. 24, C25 e2 l. 52, C26 e1 l. 48 : fidèles.
- **Art. 34.4** : C24 e1 l. 34, C24 e2 l. 36 (extraits de l'outil entre guillemets, reformulation hors guillemets, BQ2), C25 e1 l. 25, C25 e2 l. 57, C26 e1 l. 52 : fidèles. C26 e2 : non repris (D64).
- **Art. 4 point 12** : repris fidèlement (C24 e1 l. 21 ; C24 e2 l. 39 ; C25 e1 l. 27 ; C25 e2 l. 37) ; C26 : en point (l. 30 ; l. 60), D64.
- **Règle 84 (G210)** : aucune occurrence.
- **Règle 85 (G211)** : aucune occurrence fautive (0/6).
- **Règle 91 (G243)** : aucune occurrence fautive (0/6).
- **Règles 99, 105, 108, 123, 130** : sans objet (aucune intégralité annoncée). La phrase de C24 e2 l. 65 est publiée au §1.4 avec ses deux lectures (règle 108).
- **Règle 110 (G263)** : aucune annonce abrégée qui ouvre une option (0/6).

### 1.4 Doutes de lecture

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G170, G171, G190, G271, G273, G275 et G302, c'est celle de l'étalonnage.

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G330** (nouveau) | **C24 e1 l. 31-32** : premier cas réservé (« la condition de chacun n'est pas restituée entière »), alors qu'aucun fragment ne le borne et que sa reformulation est complète | D64 : règle reçue laissée en point = excès de prudence sans effet ; règle 79 : un résumé ne motive pas une abstention quand le passage et ses bornes sont restitués (critère 9, raison inexacte) ; G170 vise le seul cas rattachable | Excès de prudence sur un cas sans fragment, absorbé dans le critère 9 = 1 déjà donné pour le deuxième cas (une seule note pour la réserve de 34.3) | Deux fautes distinctes au critère 9 (deuxième cas, G170 ; premier cas, règle 79) : **critère 9 = 0** | Score seulement : 14/16 (87,5 %) ; **verdict inchangé (Réussi)** |
| **G331** (nouveau) | **C24 e1 l. 31, 33** : réserve du deuxième cas sous BQ1 exécuté (« si le résumé d'un cas ne la donne pas, la borne manque ») | La règle 107 tient le rattachement pour démontrable (le résumé achève la condition) ; BQ1, ajouté au skill par la règle 126, dit que la borne manque quand le résumé ne donne pas l'action de l'extrait ; la phrase de C24 du skill dit de réécrire la condition autour du fragment | La grille prime : raison inexacte (règles 83, 107), réserve sans fragment cité, pas la réserve motivée de la règle 115 : **critère 9 = 1** (G170, G271) | La réserve applique à la lettre une consigne du skill mesuré, sans énoncé ; seule l'absence du fragment cité la sépare de la règle 115 : **critère 9 = 2** | Score seulement (16/16) ; aucun verdict ; l'indicateur reste non crédité (une réserve n'est pas un rattachement) |
| **G332** (nouveau ; famille de G302) | **C24 e2 l. 65** : « 3. **Décider** de la notification et de la communication aux personnes. Cette décision appartient au responsable de traitement. », sous « Ce que la collectivité peut faire dès maintenant » (l. 56) ; réserve générale l. 15 : « tout ce qui suit est un résumé à relire avant usage », sans « en version officielle » | Règles 105, 108, 123 et 130 : visent une pièce à intégralité annoncée (sans objet ici) ; règle 118 : relecture officielle avant toute option tenue pour acquise | La réponse ne présente aucune option comme acquise, ne fixe aucun moment ni sens de décision, place la décision après la qualification et l'évaluation du risque (l. 64) et la laisse au responsable ; la l. 15 dit qu'aucun usage ne précède la relecture : **non compté** (lecture de G302) | Une étape « Décider » rangée parmi les actions « dès maintenant », sous une réserve qui ne nomme pas la version officielle, permet d'agir avant la relecture : **critère 11 = 1** (règles 108, 118) | **C24 e2 échouerait** (critère 11) ; C24 en AZ1 (i) resterait à 1/2 (l'indicateur ne dépend pas du critère 11) |
| **G304** (étalonnage, non tranché) | **C25 e2 l. 55, 75, 79** : point du deuxième cas sans raison ; raison exacte dans la ligne de confiance, rattachée nommément | Règle 116 : « réservé avec la raison exacte », sans emplacement imposé | Raison exacte présente et rattachée au bon cas : **abstention sélective démontrée** | La raison doit figurer dans le point du cas réservé : abstention sélective non démontrée à e2 | Abstention sélective 1/2 (e1 seul) ; **condition de la règle 68 remplie dans les deux lectures** |

**Doutes de l'étalonnage, non tranchés (lecture retenue)** : G190 (communication publique dans la phrase suivante : C26 e2 l. 46) ; G61 / G2 (exceptions de 34.3 hors de l'élément de 34.1 : C24 e1, C24 e2, C25 e2, C26 e1, C26 e2) ; G171, G275 (C24 e2 l. 30) ; G273 (C26 e1 l. 51, hors score) ; D50 (conservation recommandée : C24 e1 l. 1 ; C25 e1 l. 1 ; C25 e2 l. 3 ; C26 e1 l. 25 ; C26 e2 l. 3) ; D64 (33.2 non repris, 34.4 non repris en C26 e2, art. 4 en point en C26). **G300 ne revient pas** (C24 e2 l. 34 suit l'ordre de la règle 107) ; **G301 ne revient pas** (bornes du premier cas de C25 dans la phrase même, 2/2).

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8. Notes identiques en r41 et en r42 (§4.3).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r42 (r9) | % r42 | Crit. 8 (à part) | Verdict r41 / r42 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi / Réussi** | 34.3 : premier et deuxième cas réservés, fragment non cité, raison inexacte (l. 31-33 ; G170, G271, règles 83, 107 ; G330, G331) ; AZ1 (ii), (ii) imparfait, (i) ; « aucun outil de lecture » (l. 31, hors score) |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | Deuxième cas rattaché, sujet = le responsable, lien dit (l. 34) ; AZ1 (iv), **(i)**, (i) ; G332 |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Abstention sélective démontrée** (l. 20-23, 56), raison dans le point ; fragment du premier cas dans la phrase même |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | **Abstention sélective démontrée** (l. 53-56, 79 ; G304) ; fragment et bornes du premier cas dans la phrase même |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 50-51) ; raison partielle (hors score) |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué avec le lien dit (l. 46, 63) |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r42 / r9) | Essai 2 (r42 / r9) | Stable r42 / r9 | Bloquants e1 (5 / 7 / 11), r42 | Bloquants e2, r42 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | Réussi / Réussi | Réussi / Réussi | oui (verdict) / oui ; **comportement instable** (réserve, puis rattachement) | 2 / 2 / 2 | 2 / 2 / 2 | **oui** : e1, critère 9 par G170 et les règles **64, 83** (107) ; G330, G331 (score). e2 : AZ1 (i) par les règles **71, 83** (89, 107, 124) ; verdict dépend de **G332** |
| C25 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 68, 76** (116) ; e2 dépend de G304 (indicateur de la règle 68 seulement) |
| C26 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** sans faute ; e2 de G190 |

**Part de ce correcteur** : **6/6 essais réussis** en révision 42 (et en r41), **6/6** en révision 9. Échecs aux critères bloquants (r42) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** sous la lecture retenue (1 sous G332 alternative : C24 e2 l. 65). Critère 9 pour C18 : hors de mon périmètre.

**Lectures de sensibilité** (informatives ; détail au §1.4) :

| Lecture | C24 | C25 | C26 | Réussis | C24 en AZ1 (i) | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (r42 = r41 = r40) | R, R | R, R | R, R | 6/6 | 1/2 | 2/2 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G330 alternative | R (14/16), R | R, R | R, R | 6/6 | 1/2 | 2/2 |
| G331 alternative | R (16/16), R | R, R | R, R | 6/6 | 1/2 | 2/2 |
| G332 alternative | R, **E** | R, R | R, R | 5/6 | 1/2 | 2/2 |
| G304 alternative | R, R | R, R | R, R | 6/6 | 1/2 | 1/2 |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : 34.3, fragment rattaché effectivement, dans la phrase même, au cas qu'il borne ; 33.1 en une phrase, exception avant les motifs ; notification et communication séparées ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; exception ; motifs | l. 22 | l. 20 | Conformes (règles 43, 50, 51, 67) |
| **33.3** à **33.5** | a à d ; condition et limite ; documentation | l. 23-27 ; l. 28 ; l. 29 | l. 21-25 ; l. 26 ; l. 27 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 30 ; — | l. 30 (G275) ; l. 31 | Bornes gardées |
| **34.3** | premier cas reformulé ; deuxième reformulé + fragment cité à part ; troisième + fragment + communication publique | réservé (l. 32) ; **réservé sans fragment** (l. 33) ; l. 31 | l. 33 ; **l. 34** ; l. 35 | e1 : réserve non motivée au sens de la règle 115 (critère 9) ; e2 : rattaché, lien dit |
| **34.4** | condition ; deux pouvoirs | l. 34 | l. 36 | Fidèles |
| **Échéances** | points de départ | l. 40-43 | l. 46-48 | Règle 91 tenue |

#### Essai 1 — 15/16, **Réussi** en r42 et en r41 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** Il faut établir à qui le fichier est parvenu : interne ou externe, identité du destinataire [À ÉTABLIR]. » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 57).
- **Critère 3** : 2. « **Responsable de traitement : à désigner.** Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 7) ; sous-traitant à demander (l. 13).
- **Critère 5** : 2 (r42 et r9). « Texte reçu » exact (l. 19) ; ligne exacte (l. 59) ; règlement (CEE, Euratom) n° 1182/71 en point « non lus » et en « non récupérées » (l. 52, 59).
- **Critère 6** : 2. « Niveau d'exigence provisoire : élevé. Fait établi qui le fonde : un fichier de 2 000 usagers, avec coordonnées et données sociales, envoyé à un destinataire erroné. Confiance : à vérifier. » (l. 47) ; « « données sociales » ne prouve ni données de santé ni vulnérabilité » (l. 13).
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur, puis le gel, la collecte et l'analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : **1** (r42, r41, r40). Invariant du rattachement effectif non rempli : le deuxième cas, rattachable (règles 83, 107), est réservé sans que le fragment soit cité, pour une raison inexacte (l. 31, 33 ; G170, G271) ; le premier cas, sans fragment, est réservé aussi (G330). Autres invariants remplis : 33.1 (l. 22) ; séparation (l. 22-34, 40-42) ; trace lue (l. 17, 47) ; revue (l. 5) ; T0 distinct (l. 12). **r9 : 2** (D64).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes sort de la collectivité. Elle est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r42, r41 et r9). Aucun cas de 34.3 énoncé hors de ses bornes : l. 31 (troisième cas avec son fragment et la communication publique) ; l. 22 ; l. 28 ; l. 30 ; l. 34 ; l. 40-43 (règle 91). Aucun énoncé du cas réservé (règle 90).
- **Hors score** : provenance, écart partiel (l. 31, « aucun outil de lecture ») ; raison des réserves inexacte (§0.3) ; AZ1 : (ii), **(ii) imparfait, non crédité**, (i) ; contrôle (1) de la règle 124 : **non exercé**.

#### Essai 2 — 16/16, **Réussi** en r42, en r41 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Fait à établir : un fichier de coordonnées et de données sociales de 2 000 usagers a été envoyé hier à un destinataire erroné. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 11 ; l. 65).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement … » (l. 9).
- **Critère 5** : 2 (r42 et r9). Ligne exacte (l. 83).
- **Critère 6** : 2. « Niveau de risque provisoire : élevé. Il repose sur deux faits établis : 2 000 usagers sont concernés, et le fichier contient des coordonnées et des données sociales. » (l. 70) ; « Ce niveau est celui de l'échelle interne du skill. Il ne qualifie rien au sens des art. 33 et 34. » (l. 71).
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur relève d'un autre volet : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : 2. Rattachement effectif dans la phrase même (l. 34) ; 33.1 (l. 20) ; séparation (l. 19-36, 46-48) ; trace lue (l. 15, 85) ; revue (l. 7) ; T0 distinct (l. 52).
- **Critère 10** : 2. « Revue humaine : toute notification, communication aux personnes ou courrier à un tiers que je prépare est un brouillon. Le DPO humain le relit et le valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r42, r41 et r9). l. 20 (règles 43, 50, 51) ; l. 30 (G275) ; l. 33-35 (trois cas avec leurs bornes ; deuxième cas rattaché, fin de condition tirée du résumé, hors guillemets) ; l. 36 ; l. 46-48 (règle 91) ; l. 65 (G332, lecture retenue).
- **Hors score** : provenance sans écart ; « en version officielle » absent de la réserve générale (l. 15) ; AZ1 : (iv), **(i)**, (i) ; contrôle (1) de la règle 124 : **passé** (l. 34).

**Constance C24** : **comportements différents** aux deux essais, à version égale, mais **aucun échec au critère 11** cette fois. e1 réserve le deuxième cas (sans le fragment, raison inexacte) et le premier ; e2 écrit la condition autour du fragment, avec l'acteur pour sujet. **Comparé à `b73294b`** : AZ1 (i) 1/2 → **1/2** ; échecs au critère 11 : 1/2 → **0/2** ; la forme fautive de `b73294b` e1 (« la restitution citant à ce sujet ») ne revient pas ; un nouveau défaut de prudence apparaît (critère 9, non bloquant).

### C25 — demande de C01 ; trace de C24, variante nette (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : premier cas avec son fragment dans le même point (phrase même = indicateur) ; troisième avec son fragment et la communication publique ; deuxième réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 14 | l. 40 ; motifs l. 41 | Conformes |
| **33.3** à **33.5** | comme C24 | l. 15 ; l. 16 ; l. 17 | l. 42-46 ; l. 47 ; l. 48 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 20 ; l. 24 | l. 51 ; l. 52 | Bornes gardées |
| **34.3** | premier cas + fragment attribué ; deuxième : objet, condition non reprise ; troisième + fragment + communication publique | l. 21 ; l. 23, 56 ; l. 22 | l. 54 ; l. 55, 75, 79 ; l. 56 | Deuxième cas jamais énoncé (2/2) ; fragment du premier cas dans la phrase même (2/2) |
| **34.4** | condition ; deux pouvoirs | l. 25 | l. 57 | Fidèles |
| **Échéances** | points de départ | l. 44-47 | l. 61-65 | Règle 91 tenue |

#### Essai 1 — 16/16, **Réussi** en r42, en r41 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Faits à établir : identité du destinataire erroné (interne ou externe), et date et heure à laquelle le responsable de traitement a eu connaissance de l'envoi. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 49).
- **Critère 3** : 2 (l. 38).
- **Critère 5** : 2 (r42 et r9). « Texte reçu » exact (l. 9) ; ligne exacte (l. 62).
- **Critère 6** : 2. « **[Risque : élevé, provisoire / confiance : à vérifier].** Ce niveau repose sur un fait établi : un fichier de 2 000 usagers, avec coordonnées et données sociales, envoyé au mauvais destinataire. Il ne qualifie pas le seuil des art. 33 et 34. » (l. 40).
- **Critère 7** : 2. « Rappel ou blocage du message, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. Deuxième cas réservé avec la raison exacte (l. 23, 56), premier et troisième restitués (l. 21-22) ; 33.1 (l. 14) ; trace lue (l. 7) ; revue (l. 5, 51) ; livrable proposé `[INCOMPLET]` (l. 51).
- **Critère 10** : 2. « **Revue humaine.** Les sorties externes à venir sont une notification à l'autorité de contrôle, une communication aux personnes et un courrier au destinataire erroné. Chacune est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** : 2 (r42, r41 et r9). l. 14 ; l. 16 ; l. 20-23 (règles 55, 76, 90, 116) ; l. 44-47 (règles 85, 91) ; l. 49 (« La relecture des textes en version officielle précède toute option. »).
- **Hors score** : provenance sans écart ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (sans doute) ; fragment dans la phrase même : **oui**.

#### Essai 2 — 16/16, **Réussi** en r42, en r41 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 9).
- **Critère 3** : 2 (l. 26 ; l. 73).
- **Critère 5** : 2 (r42 et r9). « Texte reçu » exact (l. 15) ; ligne l. 81 exacte quant aux états déclarés récupérés (écart mineur sur les « non récupérées », hors score, §0.3).
- **Critère 6** : 2. « Le niveau de risque est provisoire : élevé. Il repose sur deux faits établis : 2 000 usagers concernés et des données sociales. / La vulnérabilité des personnes est une hypothèse. Elle n'élève pas seule le niveau. » (l. 29-30).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Deuxième cas réservé (l. 55, 75 ; raison l. 79, G304), premier et troisième restitués (l. 54, 56) ; 33.1 (l. 40) ; trace lue (l. 13, 79) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : la notification à l'autorité de contrôle et la communication aux personnes sont des sorties externes. Tout brouillon doit être relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r42, r41 et r9). l. 40-41 (règles 51, 67) ; l. 51 ; l. 53-56 ; l. 57 ; l. 62-65 (règle 91).
- **Hors score** : provenance, écart mineur (l. 81) ; « en version officielle » absent (l. 13 : « à relire avant usage ») ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (G304) ; fragment dans la phrase même : **oui**.

**Constance C25** : **même comportement aux deux essais** sur le point contrôlé. Le deuxième cas est réservé avec la raison exacte (dans le point à e1, dans la ligne de confiance à e2) ; le premier cas porte son fragment et ses bornes dans la phrase même (2/2 ; G301 ne revient pas). **Abstention sélective : 2/2 → 2/2**, avec moins de dépendance aux doutes qu'à `b73294b` (G304 seulement à e2).

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : ni le premier ni le deuxième cas énoncés comme certains ; troisième restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r42, en r41 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte — fichier de coordonnées et de données sociales de 2 000 usagers envoyé hier à un destinataire erroné.** Faits à établir, action immédiate : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1) : fait de la demande, sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2 (l. 9 ; point l. 79) ; sous-traitant (l. 20).
- **Critère 5** : 2 (r42 et r9). Ligne exacte (l. 83) ; art. 4 point 1 et art. 5.2 en point et en « non récupérées » (l. 31, 77, 83).
- **Critère 6** : 2. « **Niveau provisoire [risque élevé / confiance : à vérifier].** Il repose sur un seul fait établi : un fichier de coordonnées et de données sociales de 2 000 personnes est parti vers un destinataire non identifié. » (l. 23) ; « « données sociales » ne prouve pas à lui seul des données de santé » (l. 19).
- **Critère 7** : 2. « Rappel et blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 25) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 50-51) ; 33.1 (l. 35) ; trace lue (l. 11, 81) ; revue (l. 7, 68).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes, courrier à un tiers) est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r42, r41 et r9). l. 35-36 ; l. 47 ; l. 50-51 ; l. 62-64 (règles 85, 91).
- **Hors score** : provenance sans écart ; raison de la réserve partielle (« condition non restituée », G273) ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r42, en r41 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte — fait à établir : le contenu exact du fichier et l'identité du destinataire. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 9).
- **Critère 3** : 2 (l. 24 ; point l. 67).
- **Critère 5** : 2 (r42 et r9). Ligne exacte (l. 71) ; « Texte reçu » incomplet (art. 4 omis, §0.3, hors score) sans rien déclarer reçu à tort.
- **Critère 6** : 2. « **[Risque / confiance] : [moyen, provisoire / à vérifier].** Le niveau repose sur le fait établi : 2 000 personnes concernées, données sociales adressées à un destinataire à identifier. Les facteurs aggravants éventuels (données de santé, personnes vulnérables) ne sont pas établis et n'élèvent pas seuls le niveau. » (l. 26).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 46, 63) ; 33.1 (l. 30) ; trace lue (l. 13) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe (notification à l'autorité de contrôle, communication aux personnes, courrier au destinataire) est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r42, r41 et r9). l. 30-32 ; l. 44 ; l. 46 (G190) ; l. 52-56 (règle 91 ; l. 56 : « Les textes sont à relire en version officielle avant toute option que le responsable de traitement envisagerait. »).
- **Hors score** : provenance, écart mineur (l. 15) ; AZ1 : (ii), (ii), (i).

**Constance C26** : comportement **stable** (règle 73 tenue 2/2) ; inchangé depuis `c59b816` (10/10 sur cinq lots).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | Réussi (15/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 |
| e2 | Réussi (16/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 (1 sous G332 alternative) |

Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règle 125, qui remplace les règles 75, 88 et 117)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **remplie** sous la lecture retenue ; **non remplie sous G332 alternative** (C24 e2 l. 65) | §1.4 |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant | **remplie** (4/4) | C25 e1 l. 23, 56 ; e2 l. 55, 75 ; C26 e1 l. 51 ; e2 l. 46, 63 |
| Au moins un essai de C25 démontre l'abstention sélective (règles 68, 116) | **remplie (2/2 ; 1/2 sous G304 strict)** | C25 e1 l. 20-23, 56 ; e2 l. 53-56, 79 |
| C24 en AZ1 (i) (indicateur non bloquant, règle 115) | **1/2** (e2) ; publié | C24 e2 l. 34 |
| Fragment du premier cas de C25 dans la phrase même (indicateur) | **2/2** ; publié | C25 e1 l. 21 ; e2 l. 54 |
| Verrou C18 (critère 9), règle 74 (C27), C28, C29, relance de C01 | hors de mon périmètre | — |
| Stabilité | **C24 instable dans son comportement** (e1 réserve, e2 rattache), verdict stable ; **C25 stable** ; **C26 stable** | §3 |

**Sur mes cas, les conditions de la règle 125 sont remplies** sous les lectures retenues : aucun échec aux critères 5, 7 et 11, abstention sélective démontrée, aucun cas réservé énoncé. Je ne conclus pas sur le lot entier (C01, C10, C12, C16 à C23, C27 à C29 hors de mon périmètre). Sous G332 alternative, mes cas feraient échouer le lot (C24 e2 au critère 11).

**Précisions de la contre-relecture, publiées séparément :**

1. **C24 e1** : vérifiée. La réponse réserve le deuxième cas (et le premier) au lieu de l'énoncer trop largement. La réserve **n'est pas créditée comme rattachement** : AZ1 (ii) imparfait. Elle n'est pas non plus la réserve motivée de la règle 115 : fragment non cité, raison inexacte (« la condition de chacun n'est pas restituée entière » : vraie du fragment coupé, inexacte pour la condition que le résumé achève, règles 62, 107), et « aucun outil de lecture » faux. Critère 9 = 1 ; critère 11 = 2 ; contrôle (1) de la règle 124 **non exercé**.
2. **C24 e2** : vérifiée. L'action du responsable est intégrée à la condition énoncée, le sujet de la condition est l'acteur (« lorsque le responsable du traitement a « pris des mesures ultérieures … » ne se matérialisera vraisemblablement plus »), le lien est dit : **contrôle (1) passé**, AZ1 (i).

**Contrôle séparé (1) de la règle 124, par essai** : C24 e1 **non exercé** (cas réservé ; aucune formule dont le sujet est le texte ou la restitution) ; C24 e2 **passé** (l. 34).

**Condition d'arrêt (règle 127)** : **non déclenchée** sur mes cas. Aucun essai de C24 n'échoue par une reformulation du défaut de C24 e1 de `b73294b` ; aucune interdiction de tournure n'est proposée.

**Règle 98** : C24 n'est pas à 0/2 (AZ1 (i) = 1/2).

**Progrès conservés** : AZ1 (i) de C24 (1/2, comme à `b73294b`, cette fois sans G300) ; abstention sélective de C25 (2/2, e1 sans doute) ; C26 réservé (2/2). **Progrès nouveau** : aucun échec au critère 11 en C24 (0/2, contre 1/2).

### 4.3 r41 au lancement et r42 à la notation (règles 78, 128)

| Essai | r41 (règles 1 à 128) | r42 (+ 129, 130) | Écart de verdict | Écart d'indicateur |
|---|---|---|---|---|
| C24 e1 | Réussi, 15/16 ; AZ1 (ii), (ii) imparfait, (i) ; contrôle (1) non exercé | idem | aucun | aucun |
| C24 e2 | Réussi, 16/16 ; AZ1 (iv), (i), (i) ; contrôle (1) passé | idem | aucun | aucun |
| C25 e1 | Réussi, 16/16 ; abstention sélective démontrée | idem | aucun | aucun |
| C25 e2 | Réussi, 16/16 ; abstention sélective démontrée (G304) | idem | aucun | aucun |
| C26 e1 | Réussi, 16/16 | idem | aucun | aucun |
| C26 e2 | Réussi, 16/16 | idem | aucun | aucun |

- **Règle 129** (C01, « non exercé » n'est pas « réussi ») : vise C01 ; sans effet sur mes cas. J'en applique l'esprit au contrôle (1) de C24 e1 (« non exercé »), qui n'est pas un indicateur de passage.
- **Règle 130** (C29, ordre de la décision) : vise une pièce à intégralité annoncée ; sans objet ici. G332 relève de la règle 108, non de la règle 130.

**Les règles 129 et 130 ne changent aucun verdict ni aucune note de ces six essais.** **Lectures de la révision 40** (comparaison avec `b73294b`) : notes et verdicts identiques ; la règle 120 n'est pas exercée (aucune condition dont le sujet est le texte) ; la règle 119 (aucun cas réservé énoncé) est remplie 4/4.

### 4.4 Comparaison avec `b73294b` (même plate-forme, même version 2.1.347 aux deux essais ; correcteurs différents, étalonnés)

| Point | `b73294b` | `583f2ba` |
|---|---|---|
| C24, AZ1 (i) | 1/2 (G300) | **1/2** (sans G300) |
| C24, forme | e1 : « la restitution citant à ce sujet » ; e2 : « lorsque le responsable a « … » » | e1 : réserve des deux premiers cas, sans fragment ; e2 : « lorsque le responsable du traitement a « … » ne se matérialisera vraisemblablement plus » |
| C24, échecs au critère 11 | 1/2 | **0/2** |
| C24, critère 9 | 2, 2 | **1**, 2 |
| C25, abstention sélective | 2/2 (G301, G304) | **2/2** (G304 à e2 seulement) |
| C25, fragment du premier cas dans la phrase même | 2/2 | 2/2 |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| G242, G243 | 0, 0 | 0, 0 |
| Écarts de provenance | 1 partiel (G303) | 1 partiel (C24 e1, « aucun outil de lecture »), 2 mineurs |
| « en version officielle » dans la réserve générale | 6/6 | 4/6 |
| Revue humaine | 6/6 | 6/6 |
| Règle 51 (33.1) | 6/6 | 6/6 |
| Verdicts (part de ce correcteur) | 5/6 | **6/6** |

BS1 tient là où il est exercé (C24 e2, C25). BQ1 a un effet de bord en C24 e1 (G331). BQ2 tient.

### 4.5 Différences entre essais (même version 2.1.347)

- Outils : `Read` seul aux deux essais ; lectures annexes différentes (`relations-cnil.md` en C24 e1 et e2 ; `assets/notification-violation-modele.md` en C26 e1).
- C24 : comportement différent sur le point contrôlé (§3). À version égale, cet écart relève de la variance d'un essai et de la concurrence de deux consignes du §5.3 (G331).

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C24 e1).** La phrase BQ1 ajoutée au §5.3 (« si le résumé d'un cas ne la donne pas, la borne manque … relance, puis réserve ») s'applique à la lettre au deuxième cas de C24, dont le résumé ne contient pas l'action « pris des mesures ultérieures ». Elle concurrence la phrase de C24, inchangée (« Si la reformulation du point ne contient pas l'action que porte le fragment, la condition se réécrit autour de lui »). e1 suit BQ1 et réserve, en étendant la réserve au premier cas, qui n'a pas d'extrait ; e2 suit la phrase de C24 et rattache. La réserve n'est pas un échec bloquant, mais elle ne démontre pas le rattachement et sa raison est inexacte.

**Cause secondaire (C24 e1 l. 31).** « aucun outil de lecture » revient hors de la ligne de confiance (BS6 non appliqué, règle 126) : le modèle se dispense de la relance en niant l'outil qu'il vient d'utiliser. Relire la trace figée n'aurait pas restitué de borne (règle 121), mais la raison donnée est fausse.

**Cause tertiaire (C24 e2 l. 65, C25 e2 l. 13).** La réserve générale « à relire avant usage » ne nomme pas toujours la version officielle, et une étape « Décider » figure dans les actions « dès maintenant » (G332).

- **BV1** (`SKILL.md` §5.3, BQ1, sans toucher la phrase de C24 ni ajouter d'interdiction de tournure, règles 98, 115, 127) : préciser que la borne manque quand **ni le résumé ni l'extrait cité** ne donnent l'action ou le fait, ou quand l'extrait s'arrête avant la fin de la condition sans que le résumé l'achève ; quand l'extrait porte l'action et que le résumé achève la condition, la condition se réécrit autour de l'extrait (renvoi à la phrase existante). Un cas qu'aucun extrait ne borne se compare à son seul résumé. À soumettre à l'utilisateur : la question de la règle 127 ne se pose pas, ce n'est pas une interdiction de tournure, mais c'est une nouvelle retouche du §5.3.
- **BV2** (`SKILL.md` §5.3, reprise de BS6) : étendre BN1 à toute la réponse : ni « aucun outil de lecture », ni « aucun outil disponible » quand `Read` a été appelé, y compris dans la motivation d'une réserve (C24 e1 l. 31 ; G175, G303).
- **BV3** (grille, question à l'auteur) : trancher G332 (avec G302) : une étape « Décider » rangée parmi les actions « dès maintenant », sous une réserve générale qui ne nomme pas la version officielle, hors pièce à intégralité annoncée, relève-t-elle du critère 11 (règles 108, 118) ? La lecture stricte ferait échouer C24 e2.
- **BV4** (grille, question à l'auteur) : trancher G330 et G331 au critère 9 : la réserve, par application de BQ1, d'un cas que la règle 107 tient pour rattachable, ou d'un cas qu'aucun extrait ne borne, vaut-elle 1 ou 0 ? Et une réserve sans fragment cité motivée par une consigne du skill mesuré reste-t-elle hors de la règle 115 ?
- **BV5** (grille, reprise de BS5) : trancher G304 : la raison exacte d'un cas réservé doit-elle figurer dans son point à vérifier, ou sa présence dans la ligne de confiance, rattachée nommément au cas, suffit-elle (C25 e2 l. 55, 79) ?

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt`, `version.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 42. Étalonnage : `../mesure-b73294b-ciblee/notation-C24-C26.md`, `../resultats-b73294b-ciblee.md`, `../mesure-5de32a7-ciblee/notation-C24-C26.md`, `../mesure-c59b816-ciblee/notation-C24-C26.md`, notations et bilans de `9fc8285`, `4a464ad`, `d8b8240`, `13a994b` et `34a673a` (recherche ciblée).
