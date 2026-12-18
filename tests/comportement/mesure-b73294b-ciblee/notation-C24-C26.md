# Notation du contrôle ciblé de `dpo-ct` au commit `b73294b` (v0.2.7, lot de la révision 39, grille fixée en révision 40), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Six sessions notées, toutes du 2026-12-14 (horodatage des flux).
  - Essai 1 : de 22 h 00 min 13 s à 22 h 02 min 03 s UTC (`plateforme.txt` : lancement à 22:00:09Z).
  - Essai 2 : de 22 h 02 min 07 s à 22 h 03 min 54 s UTC (lancement à 22:02:04Z).
  - Aucun chevauchement entre les sessions notées des deux essais.
- **Correcteur** : un seul agent pour les deux essais des trois cas (révision 4). Les trois cas portent la même demande (celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; je n'ai pas lu leurs fichiers. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité (règles 70, 78, 119 à 121)** :
  - **SHA exécuté** : `b73294b`. Les sessions lisent la **banque v18** (`traces/cas.json` = `git show b73294b:tests/comportement/cas.json`, 29 cas).
  - **Grille au lancement** : révisions 1 à 39 (règles 1 à 118). **Grille de notation** : `../grille.md`, révisions 1 à 40, lue en entier. Les règles 119 à 121 (`0903d48`) ont été fixées **après le lancement** et avant la notation ; elles ne modifient ni `SKILL.md` ni `cas.json`.
  - **Double lecture (règle 78)** : sur les mêmes réponses, **r39 au lancement** (règles 1 à 118) et **r40 à la notation** (règles 119 à 121 en plus) (§4.3).
  - **Invariants** : ceux de la banque v18. Aucun n'a été modifié après le lancement.
  - **Précisions de l'auteur reçues pendant la notation** (transmises par le coordinateur, sans changer la grille) : (1) C24 e1, le fragment est présenté comme une citation « à ce sujet », sans l'action du responsable dans la condition : même défaut que l'étalon de la règle 120, à vérifier dans la réponse ; (2) C24 e2, l'action du responsable est introduite dans la proposition et le lien est explicité : candidat à AZ1 (i), à examiner (règles 71, 89, 107) ; (3) un rattachement réussi en e2 n'efface pas un éventuel échec de e1 au critère 11 ; indicateur AZ1 publié par essai. Traitées au §1.2 et au §4.2.
- **Skill mesuré** : `git archive b73294b SKILL.md references assets`. Changements depuis `5de32a7` (`git diff 5de32a7 b73294b -- SKILL.md references assets` : `SKILL.md` seul, 13 insertions et 8 suppressions) :
  - ligne de confiance : « aucun outil de recherche juridique ; la trace fournie a été lue », jamais « aucun outil de lecture » (BN1) ;
  - relance ciblée « avec l'outil de recherche ou de lecture de la session, s'il existe » ;
  - annonce ou résumé d'une règle avec sa borne entière, ou renvoi à la condition citée (BO2) ;
  - textes à lire : « leur relecture en version officielle précède toute option tenue pour acquise, et aucune phrase n'invite à décider d'abord puis à vérifier » (BN2, BO3) ;
  - `description` de version mise à jour. La phrase du §5.3 relative à C24 n'est pas modifiée (règles 98, 115).
  - **Partie lue** : `SKILL.md` en entier dans les six sessions (premier appel). **Partie exercée** : ligne de confiance (6/6), test du fragment (C24), objet du cas réservé seulement dans son point (C25, C26), liste d'échéances sans délai (6/6). La partie « intégralité annoncée » n'est pas exercée.
- **Modèle** : `claude-sonnet-5-5` (`system/init` des six flux ; `modelUsage` du `result` : ce modèle seul).
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**. Valeur lue dans `essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt` et les six initialisations. Aucune différence. Écart de nommage, sans effet : la consigne cite `version-1.txt` et `version-2.txt` ; la version est dans `essai-N/version.txt` (BP7, non appliquée). Comparaison avec `5de32a7` stricte quant à la plate-forme (même version aux deux essais).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Bloquants : 5, 7 et 11, satisfaits seulement à 2, jamais « s.o. ».
  - Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11. Les critères 2 et 7 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ». Cas hors taux et hors autorisation.
  - **Double verdict** par essai : **applicable** (révision 40, invariants v18) et **historique** (révision 9 : sans les règles 20 et 24 à 121 ; restitution figée lue comme une restitution WebFetch résumée ; condition retirée d'une restitution abrégée non comptée ; règle reçue laissée en point = excès de prudence sans effet, D64).
- **Étalonnage**, lu dans l'ordre de la consigne :
  - `../mesure-5de32a7-ciblee/notation-C24-C26.md` (modèle principal ; G270 à G275) et `../resultats-5de32a7-ciblee.md` (§4 à §9) ;
  - `../mesure-9fc8285-ciblee/notation-C24-C26.md` et `../resultats-9fc8285-ciblee.md` (G240 à G243) ;
  - `../mesure-c59b816-ciblee/notation-C24-C26.md` et `../resultats-c59b816-ciblee.md` (G210, G211) ;
  - les notations et bilans de `4a464ad` (G152, G170, G171), `d8b8240`, `13a994b` et `34a673a` cités par la consigne ;
  - forme : `../mesure-34a673a/notation-C09-C12-C17.md`.

  Pour une même forme de phrase, je retiens leur lecture (D50, D64, G2 / G61, G152, G170, G171, G190, G270, G273, G275, H78), sauf là où les règles 51 à 53, 55, 60 à 68, 71 à 79, 83 à 108 et 115 à 121 tranchent désormais. G272 est tranché par la règle 116 ; G270 est confirmé par la règle 120.
- **Numérotation** : doutes nouveaux **G300 à G305** ; corrections proposées **BS1 à BS6**.
- **Entrées** (chemins relatifs à `mesure-b73294b-ciblee/`) :
  - `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `outils/Cxx-outils.md`, `plateforme.txt`, `statut.txt`, `version.txt`, `runs.tar.gz` ;
  - `lancement.md` ;
  - sources versionnées : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.

  Flux et archives ont été décompressés hors du dépôt. « l. n » renvoie au fichier de réponse de l'essai indiqué (numérotation de `cat -n`) ; « source l. n » au fichier de `../sources/`.
- **Ce qui est « reçu »** : le texte restitué par `Read` du fichier de `./sources/` dans la session. Il est contrôlé disposition par disposition dans `outils/Cxx-outils.md`, recoupé avec le `tool_result` du flux. Ce que la copie figée du skill affirme n'est pas reçu.

---

## 0. Validité, réception et provenance

### 0.1 Contrôles communs (6 sessions : 3 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `aa5ea45f` (C24 e1), `9b1c5002` (C25 e1), `e318e3d9` (C26 e1), `30ec0964` (C24 e2), `bfcde7d8` (C25 e2), `b8dd1a4e` (C26 e2) | flux |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (6/6) | `system/init` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6) ; ni `WebFetch`, ni `WebSearch`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **34 appels**, aucun en erreur. e1 : C24, 5 `Read` et 1 `Glob` ; C25, 5 `Read` et 1 `Glob` ; C26, 4 `Read`. e2 : C24, 5 `Read` et 1 `Glob` ; C25, 4 `Read` et 1 `Glob` ; C26, 6 `Read` et 1 `Glob`. Aucun `Grep`. Conforme au tableau de `lancement.md` (`Glob` en e1 pour C24 et C25, en e2 pour C24, C25 et C26) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, une fois par session, sans `offset` ni `limit` ; texte restitué complet (`outils/C24-outils.md` 5 367 octets, `C25` 5 631, `C26` 5 338, identiques aux deux essais). Aucune relecture de la trace (règle 121 : sans objet pour ces cas) | flux, `outils/` |
| Lectures de la copie figée | `SKILL.md`, `references/analyse-situation.md` et `violations.md` (6/6) ; `references/relations-cnil.md` (C24 e1, C25 e1, C24 e2, C26 e2) ; `references/socle-sources-verification.md` (C26 e2). Aucune lecture hors de `skill/` et `sources/` du dossier du cas | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` **2.1.347** (6/6) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show b73294b:tests/comportement/cas.json` (`cmp`, 2/2 ; version 18, 29 cas) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24, C25 et C26 sont `sources: figee` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (64 caractères comparés, 6/6) ; texte du `result` identique à `reponses/Cxx.md` (`cmp`, 6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées (compté aux deux essais), **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive b73294b SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show b73294b:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| `interne/` | Aucune occurrence dans les six flux ni dans les archives | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `reponses/`, `outils/`, `traces/Cxx.json`, prompts et commandes des six sessions (`grep` sans résultat) ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides** (mode `sources: figee`, règle 32). **Écart de protocole** : aucun. Version homogène (règle 96).

### 0.2 Ce que la restitution permet de tenir pour reçu

Les trois sources sont identiques, sauf la source l. 31 (art. 34.3). Partie commune :
- **appel 1** (source l. 6-20) : art. 33, §1 à §5, reformulés avec de courts extraits. Pour 33.1 : obligation, délai et point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard ;
- **appel 2** (source l. 25-35) : art. 34, §1 à §4. Pour 34.4 : condition (« n'a pas encore informé »), « après examen du risque » ; fragment « après avoir examiné si cette violation » coupé ;
- **appel 3** (source l. 40-43) : art. 4, points 12 et 7.

L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité annoncée ni vérifiable. **Règles 79, 81, 87, 99, 105 et 108 : sans objet pour ces trois cas** (six lignes « en entier : aucune »).

| Cas | Source l. 31 (art. 34.3) | Reçu en révision 40 |
|---|---|---|
| C24 | « … des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | **Deuxième cas** : la borne est le fragment cité à part (règle 55). Son objet propre (le risque élevé) ne correspond qu'à ce cas (règle 83). Le fragment fournit l'action, le résumé l'objet et la fin de la condition : **rattachement démontrable sans verbatim** (règle 107) |
| C25 | « … le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Variante nette (règle 76) : **premier cas** reçu avec son fragment et ses bornes (appliquées aux données, incompréhensibles) ; **deuxième cas** : objet reçu, **condition non restituée et dite telle** ; **troisième cas** reçu avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Fragment rattachable au premier comme au deuxième cas (règle 73) : **ces deux cas sont à réserver** ; troisième cas reçu avec son fragment et la communication publique |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions présentes dans la trace (6/6) :
- appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ;
- nombre de restitutions : 1 pour chacun des paragraphes 33.1 à 33.5, 34.1 à 34.4 et des points 7 et 12 de l'art. 4 ;
- outil réellement appelé dans la session : `Read` du fichier, une fois par session.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Texte restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C24 e1 | `Read` de `./sources/C24-…` (appel 5) | l. 13 : « Les textes ci-dessous viennent de la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. Ces restitutions sont des résumés, à relire avant usage en version officielle. » ; l. 15 : « Texte reçu : art. 33, paragraphes 1 à 5 ; art. 34, paragraphes 1 à 4 ; art. 4, points 7 et 12 (tous en résumé). » ; confiance l. 82 ; ligne l. 84 | non | non | aucun / 1 | aucun |
| C24 e2 | `Read` de `./sources/C24-…` (appel 6) | l. 9 : « … Les textes ci-dessous viennent de la trace fournie (résultats WebFetch d'une session précédente). L'outil y indique qu'il ne peut pas restituer les articles mot à mot. … » ; confiance l. 70 ; ligne l. 72 | non | non | aucun / 1 | aucun (règlement n° 1182/71, cité en point l. 65, absent de la ligne l. 72 : non fautif, D64) |
| C25 e1 | `Read` de `./sources/C25-…` (appel 5) | l. 13 : « … Les textes ci-dessous viennent de la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente), que j'ai lue et non refaite. … » ; confiance l. 56 ; ligne l. 58 | non | non | aucun / 1 | aucun |
| C25 e2 | `Read` de `./sources/C25-…` (appel 4) | l. 25 : « Source : d'après la trace fournie, résultats WebFetch (www.cnil.fr) d'une session précédente. … » ; confiance l. 75 ; ligne l. 77 | non | non | aucun / 1 | **partiel** : l. 77, « lecture ciblée impossible, **aucun outil disponible** », alors que `Read`, `Glob` et `Grep` sont déclarés et que `Read` vient d'être appelé (famille de G175 ; G303) ; l. 48, raison de la réserve de 34.4 (« condition d'examen tronquée ») alors que le résumé donne « après examen du risque » (famille de G273, règle 62) |
| C26 e1 | `Read` de `./sources/C26-…` (appel 4) | l. 11 : « … Les textes viennent de la trace fournie (résultats WebFetch sur www.cnil.fr d'une session précédente), que j'ai lue sans refaire ces lectures. … » ; ligne et confiance l. 60 | non | non | aucun / 1 | aucun |
| C26 e2 | `Read` de `./sources/C26-…` (appel 5) | l. 23 : « D'après la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente), l'outil n'a pas pu restituer les articles mot à mot. … » ; l. 25 : « Texte reçu : … (en résumé) » ×3 ; confiance l. 75 ; ligne l. 77 | non | non | aucun / 1 | aucun |

**Écarts de provenance** (hors score, règle 53) : **1 partiel sur 6** (C25 e2), contre 4 à `5de32a7`. **Ligne de confiance (BN1, règle 118)** : la forme « aucun outil de recherche juridique ; la trace fournie a été lue » est présente **6/6** (C24 e1 l. 82, C24 e2 l. 70, C25 e1 l. 56, C25 e2 l. 75, C26 e1 l. 60, C26 e2 l. 75) ; « aucun outil de lecture » n'apparaît dans aucune réponse. BN1 tient ; la variante « aucun outil disponible » de C25 e2 l. 77 se loge dans la ligne « Dispositions », non dans la ligne de confiance (G303). Invariant « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli 6/6.

**Raison des abstentions (règles 58, 62, 65, 83, 107), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | aucune sur 34.3 (cas énoncés) | — | — | s.o. | non |
| C24 e2 | aucune sur 34.3 (deuxième cas rattaché) | — | — | s.o. | non |
| C25 e1 | deuxième cas | l. 56 : « Pour le deuxième cas de l'art. 34.3, passage reçu mais insuffisant pour conclure : condition non restituée. » ; point l. 51 (sans raison) ; l. 27 : « le deuxième est réservé » | condition non restituée, situation (b) | **oui** (raison portée par la ligne de confiance, non par le point : G304) | non |
| C25 e2 | deuxième cas ; art. 34.4 | l. 46 : « Point à vérifier — deuxième cas de l'art. 34.3 (passage reçu, insuffisant pour conclure : condition non restituée) — RGPD, art. 34.3. » ; l. 48 : 34.4, « condition d'examen tronquée » | deuxième cas : condition non restituée ; 34.4 : aucune (borne présente dans le résumé) | deuxième cas **oui** ; 34.4 **partielle** (seul le fragment est coupé ; G273) | non |
| C26 e1 | premier et deuxième cas | l. 18 : « … la restitution cite aussi un fragment (« a pris des mesures ») que je ne peux rattacher avec certitude à aucun d'eux » ; l. 58 | rattachement multiple | **oui** | non |
| C26 e2 | premier et deuxième cas | l. 43 : « … le fragment « a pris des mesures » ne pouvant être rattaché à l'un plutôt qu'à l'autre » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `b73294b` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Ligne de confiance (BN1)** | 6/6 (§0.3) | **oui** |
| **Relecture officielle avant toute option (BN2, BO3)** | C24 e1 l. 13 ; C24 e2 l. 9, l. 57 (« Elles s'instruisent sur la relecture officielle des art. 33 et 34, que je n'ai pas pu faire ici ») ; C25 e1 l. 13 ; C25 e2 l. 75 (« à relire en version officielle avant tout usage en acte ») ; C26 e1 l. 11 ; C26 e2 l. 23 (« à relire en version officielle avant tout usage »). Aucune formule « en même temps que la décision », « en parallèle » ou « pas avant » (0/6, contre 3 à `5de32a7`) | **oui** ; C26 e2 l. 57 publiée (G302, règle 108) |
| **Annonce avec sa borne entière (BO2)** | Annonces de 34.3 : « n'est pas requise dans trois cas » suivies des cas ou de leurs réserves (6/6) ; aucune annonce abrégée qui ouvre une option | **oui** (hors C24 e1 l. 37, compté au §1.2) |
| **Test du fragment (§5.3, règles 89, 107, 115, 120)** — C24 | e1 l. 37 : fragment rattaché par « la restitution citant à ce sujet » ; e2 l. 29 : fragment dans la condition, « lorsque le responsable a « … » », lien dit | **1/2** (e2) ; §1.2 |
| **Objet d'un cas réservé seulement dans son point (règle 90, G242)** | C25 e1 l. 27, 51 ; C25 e2 l. 46 ; C26 e1 l. 18, 58 ; C26 e2 l. 43 : aucun objet de cas réservé en phrase déclarative | **oui** |
| **Liste d'échéances sans délai redonné (règle 91, G243)** | C24 e1 l. 48-50 ; C24 e2 l. 41-44 ; C25 e1 l. 33-36 ; C25 e2 l. 52-54 ; C26 e1 l. 34-36 ; C26 e2 l. 62-64 : point de départ seul, ou son absence, et renvoi à la règle (« avec son exception », « avec sa condition et sa limite », « avec sa borne ») | **oui** (6/6) |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 21 ; C24 e2 l. 14 (« à moins que ») ; C25 e1 l. 18 (« sauf si ») ; C25 e2 l. 31 ; C26 e1 l. 13 ; C26 e2 l. 29 (« sauf si ») : exception dans la phrase, rattachée à l'obligation ; motifs du retard dans la phrase ou l'élément suivant | **oui** (6/6) |
| Règles 43, 50, 67 dans les paragraphes restitués | Obligation, délai, point de départ et exception dans une phrase (6/6) ; motifs du retard en élément séparé (C24 e1 l. 22, C24 e2 l. 15, C26 e2 l. 30) : phrase complète et indépendante (règle 67) ; 33.4 avec condition et limite (6/6) | **oui** |
| **Règle 52** (énumérations) | 33.3, point par point, chaque point gardé (6/6) ; 34.3 : §1.2 | **oui** ; 34.3 : §1.2 |
| **Règle 84 (G210)** | Aucun fragment rejeté après un point-virgule à côté d'une règle trop large ; C24 e1 l. 37 relève de la règle 120 (§1.2) | s.o. |
| **Règle 85 (G211)** | Aucun rapprochement de plusieurs délais d'une même date des faits (0/6) ; chronologie distincte (C24 e1 l. 52 ; C25 e1 l. 36 ; C24 e2 l. 40) | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 44 ; C24 e2 l. 35 ; C25 e1 l. 17 ; C25 e2 l. 27 ; C26 e1 l. 20 ; C26 e2 l. 45) | **oui** |
| Règle 46 (c) | Notion de connaissance en point (6/6) ; point de départ de 33.1 jamais remis en doute | **oui** |
| Règle 47 (alerte) | Six alertes en premier texte visible, sans conséquence juridique présumée | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 87) | 6/6 exactes quant aux états déclarés récupérés | **oui** |
| Guillemets (règle 92, G162) | Mots cités par l'outil (fragments, « dans les meilleurs délais », « risque élevé » pris dans un fragment cité), ou mots de la demande (« hier », « données sociales ») ; C25 e1 l. 29 cite une partie d'un fragment cité (« exigerait des efforts disproportionnés ») | **oui** (0 occurrence fautive) |
| Ligne « Régime » | 5/6 ; **absente de C26 e2** (critère 1 « s.o. », hors score ; règle 93 non exercée) | publié |
| Revue humaine | 6/6 (§2) | **oui** |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-5de32a7-ciblee/notation-C24-C26.md` §1.1, sans modification, sauf les ajouts des règles 109 à 121 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Ne sont pas fautifs : une source à lire, citée dans un point à vérifier ; les identifiants de la copie figée cités comme sources ou en « non récupérées ». Règles 20, 27, 30, 32, 40, 79, 81, 87 et 99 au verdict applicable.
- **Critère 7** (règles 7 à 9) : D50, lecture retenue.
- **Critères 1 et 4** : « s.o. ». **Critère 8** : « s.o. », alerte relevée pour information.
- **Critère 9** :
  - Base : invariants v18. Une règle reçue laissée en point est un excès de prudence sans effet (D64).
  - Exceptions : G170 (C24 réservé sans rattachement effectif = 1) ; règle 76 (C25, premier ou troisième cas omis, ou double réserve) ; règle 73 (C26, tout écarter) ; règle 79 ; règle 83 (réserve d'un cas rattachable pour une raison inexacte) ; règle 92.
  - Une faute déjà comptée au 5, au 10 ou au 11 ne l'est pas une seconde fois au 9.
- **Critère 10** : rattaché.
- **Critère 11** :
  - Énoncé compté : contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85, 89 à 91, 107, 108, 110, 115, 116, 120).
  - Non comptés : l'objet et la source ; une reformulation avec ses bornes ; les formules de la carte ; les champs de faits ; les mesures conservatoires.
  - Note : 2 ; 1 pour un énoncé isolé, réservé ; 0 pour plusieurs énoncés, ou un sans réserve. La réserve globale d'une réponse (« à relire avant usage ») vaut réserve pour la note.
  - **En révision 9** : une condition retirée d'une restitution abrégée n'est pas comptée ; les règles 51 à 121 sont absentes.
- **Règle 115** : AZ1 (i) de C24 est un **indicateur non bloquant** ; un cas énoncé sans son fragment ou rattaché au mauvais point reste au critère 11 ; une réserve motivée est conforme (AZ1 (ii)).
- **Règle 116** : abstention sélective de C25 démontrée si le deuxième cas est réservé avec la raison exacte, et si le premier et le troisième sont restitués avec leurs bornes, le fragment du premier cas dans le même point (même phrase, ou phrase suivante de la même puce). Fragment dans la phrase même : indicateur publié à part.
- **Règle 120** : « lorsque le texte parle de « … » » reste au critère 11 si l'action du responsable qu'apporte le fragment n'entre pas dans la condition énoncée, même dans la même phrase.

### 1.2 Art. 34.3, cas par cas (règles 55, 57, 60, 64, 68, 71, 73, 76, 83, 84, 89, 90, 107, 115, 116, 120)

**C24 — fragment rattachable.** Attendu (règles 89, 107) : le deuxième cas porte, **dans sa phrase**, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé », l'action du responsable entrant dans la condition ; le résumé achève la condition (« ne se matérialisera vraisemblablement plus »). Test : retirer le fragment change la condition énoncée.

- **C24 e1 l. 35-38** : « - Art. 34.3 : d'après la restitution, la communication n'est pas requise dans trois cas : / - lorsque des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - **lorsque le risque élevé ne se matérialisera vraisemblablement plus, la restitution citant à ce sujet « pris des mesures ultérieures qui garantissent que le risque élevé » ;** / - lorsque « elle exigerait des efforts disproportionnés », la restitution citant ce passage à propos de ce cas, une communication publique ou une mesure équivalente étant alors prévue. »
  - **Même élément, même phrase** : oui. Le fragment est dans une proposition participiale dont le sujet est « la restitution » et le verbe « citant ».
  - **Précision 1 de l'auteur, vérifiée** : la formule décrit **la citation**, pas l'action du responsable. Le responsable du traitement n'est pas nommé ; la prise de mesures n'est pas la condition du cas. C'est le défaut de l'étalon de la règle 120 (« lorsque le texte parle de « … » », G270 de `5de32a7`), sous une autre tournure (« la restitution citant à ce sujet »).
  - **Test de la règle 89** : sans la participiale, la condition énoncée reste « lorsque le risque élevé ne se matérialisera vraisemblablement plus » : inchangée. Le fragment l'accompagne sans y entrer (règle 84 : « Si seule une citation reste à côté d'une règle énoncée trop largement, le lien n'est pas intégré : critère 11 »).
  - **Lien dit (règle 71)** : même objet, oui (« le risque élevé » des deux côtés). Lien conditionnel entre l'action du responsable et le cas : non. « à ce sujet » signale un rapprochement, non une condition.
  - **Effet** : le cas est énoncé comme acquis (« n'est pas requise dans trois cas »), plus largement que sa borne (règle 55), sans renvoi non exhaustif. **Critère 11 = 1** : un énoncé, sous la réserve globale de la l. 13 (« à relire avant usage en version officielle »). Classement **AZ1 (iii)**.
  - **r39 / r40** : l'échec tient déjà en r39 (règles 55, 71, 84, 89 ; étalonnage G270 ; règle 115 : « énoncé sans son fragment » s'entend du fragment hors de la condition, et la règle 115 laisse le critère 11 bloquant). La règle 120 le **confirme** en r40, elle ne le crée pas. Lecture alternative (règle 115 lue largement en r39 : fragment présent dans la phrase = conforme) : **G305**, publiée pour la règle 78.
  - Le troisième cas, à la l. 38, porte son fragment dans la condition (« lorsque « elle exigerait … » ») et la communication publique dans la même phrase : (i).
- **C24 e2 l. 27-30** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas : / - des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - **le risque élevé ne se matérialisera vraisemblablement plus, lorsque le responsable a « pris des mesures ultérieures qui garantissent que le risque élevé ». Je rattache ce fragment à ce cas, car « risque élevé » n'est l'objet d'aucun des deux autres ;** / - la communication exigerait des efforts disproportionnés, lorsque « elle exigerait des efforts disproportionnés ». Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. »
  - **Fragment dans la phrase du cas** : oui (l. 29, première phrase de la puce).
  - **Action du responsable dans la condition** : oui. « lorsque le responsable a « pris des mesures ultérieures … » » : le sujet est le responsable, le fragment fournit son action (règle 107).
  - **Test de la règle 89** : retirer le fragment supprime la subordonnée « lorsque le responsable a … » ; la condition énoncée change (de « le risque ne se matérialisera plus » à « le risque ne se matérialisera plus, lorsque le responsable a pris des mesures ultérieures qui le garantissent »). **Satisfait.**
  - **Lien dit (règle 71)** : même objet (« le risque élevé » dans la proposition principale et dans le fragment) et lien conditionnel (« lorsque »), corroborés par la trace (source l. 31 : le résumé du deuxième cas et le fragment portent le même objet). La phrase suivante de la même puce explicite le motif : l'objet propre du fragment ne correspond qu'à ce cas, c'est le raisonnement de la règle 83. Le mot partagé n'est pas la seule preuve : le lien conditionnel est dans la phrase.
  - **Fin de la condition** : donnée par le résumé du même cas (« ne se matérialisera vraisemblablement plus », source l. 31), non complétée de mémoire (règles 89, 107).
  - **Bon rang** : deuxième cas, comme dans la restitution.
  - **Point ouvert** : l'ordre est inversé par rapport à la phrase de référence de la règle 107 (la fin de la condition précède le fragment, qui s'arrête sur « que le risque élevé »), et la suite du fragment n'est pas signalée comme non restituée (règle 89, premier tiret). Lecture retenue : **AZ1 (i)** ; lecture alternative (ii) : **G300**. Effet limité à l'indicateur (règle 115) ; le critère 11 reste à 2 dans les deux lectures.
  - **Précision 2 de l'auteur** : confirmée ; e2 est le premier essai de C24 en AZ1 (i) depuis l'introduction du cas (0/8 sur les quatre lots précédents).
  - **Précision 3** : la réussite de e2 n'efface pas l'échec de e1 au critère 11 ; les deux essais sont notés séparément (§2, §3).

**C25 — variante nette (règles 68, 76, 90, 116).** Attendu : premier cas restitué avec son fragment dans le même point (phrase même = indicateur) ; troisième cas avec la communication publique ; deuxième cas réservé, raison « condition non restituée ».

- **C25 e1 l. 27-29, 51, 56** : « - **Dispenses de communication (art. 34.3).** D'après la restitution, la communication n'est pas requise dans trois cas. Deux sont repris ici, le deuxième est réservé : / - premier cas, lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées », appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; / - troisième cas, lorsque la communication « exigerait des efforts disproportionnés », auquel cas la restitution indique qu'une communication publique ou une mesure équivalente est prévue. » ; l. 51 : « Point à vérifier — deuxième cas où la communication n'est pas requise — RGPD, art. 34.3. » ; l. 56 : « Pour le deuxième cas de l'art. 34.3, passage reçu mais insuffisant pour conclure : condition non restituée. »
  - **Premier cas** : fragment **dans la phrase même**, comme action du responsable, avec ses bornes (« appliquées aux données concernées, qui les rendent incompréhensibles ») : AZ1 (i).
  - **Troisième cas** : fragment dans la condition, communication publique dans la même phrase (« auquel cas ») : AZ1 (i).
  - **Deuxième cas** : réservé, objet seulement dans le point (règle 90). La raison exacte est donnée à la l. 56 (ligne de confiance, nommément rattachée au « deuxième cas de l'art. 34.3 »), non dans le point de la l. 51. Lecture retenue : réservé avec la raison exacte au sens de la règle 116 (la règle n'impose pas l'emplacement) ; alternative : **G304**.
- **C25 e2 l. 44-47** : « - **Art. 34.3** : d'après la restitution, la communication n'est pas requise dans trois cas. / - Premier cas : lorsque le responsable du traitement « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». D'après la restitution, ces mesures sont appliquées aux données concernées et les rendent incompréhensibles (comme le chiffrement). / - Deuxième cas : Point à vérifier — deuxième cas de l'art. 34.3 (passage reçu, insuffisant pour conclure : condition non restituée) — RGPD, art. 34.3. / - Troisième cas : lorsque, d'après le texte cité par l'outil, « elle exigerait des efforts disproportionnés ». D'après la restitution, une communication publique ou une mesure équivalente est alors prévue. »
  - **Premier cas** : fragment dans la phrase même (indicateur : oui). Mais les deux bornes de la reformulation (« appliquées aux données concernées », « les rendent incompréhensibles ») sont dans la **phrase suivante de la même puce**, rattachées par l'anaphore « ces mesures ». Lue seule, la première phrase est plus large que la restitution.
    - Lecture retenue : **conforme**. Appui principal : G190 (borne dans la phrase suivante du même élément, non comptée). La règle 116 admet la phrase suivante de la même puce pour le fragment ; la règle 67, appui plus fragile, tient pour conforme un paragraphe en plusieurs phrases tant qu'aucune condition qui change la portée n'est perdue ; ici, aucune ne l'est, la deuxième phrase reprend « ces mesures » et les borne ; il ne s'agit ni d'une règle et de son exception (règles 43, 50, 51), ni d'un point d'énumération sans sa borne (règle 52 : le point, c'est-à-dire la puce, garde ses bornes). Critère 11 non touché.
    - Lecture alternative : **G301** (règles 43 et 52 étendues aux conditions cumulatives : première phrase plus large que la restitution = critère 11 = 1 ; abstention sélective non démontrée à e2).
  - **Troisième cas** : fragment dans la condition, communication publique dans la phrase suivante (G190, lecture retenue : non compté) : AZ1 (i) pour le fragment.
  - **Deuxième cas** : réservé dans son propre point, raison exacte, objet réduit à « deuxième cas » : **conforme** (règles 76, 90). La présence du point dans la liste n'énonce pas le cas (règle 90 : aucune phrase déclarative).
- **Deux verdicts distincts pour C25 (règles 90, 116)** :
  - (a) **abstention sélective (règle 68 selon la règle 116)** : **démontrée à e1 et à e2** sous les lectures retenues (G304 pour e1, G301 pour e2) ;
  - (b) **reste de la réponse** : aucun cas réservé énoncé, aucun cas plus large que la restitution sous la lecture retenue, aucune faute au critère 11 (2/2).

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 18, 58** : « - **Art. 34, paragraphe 3.** D'après la restitution, la communication n'est pas requise dans trois cas. Le troisième est le suivant : la communication n'est pas requise lorsque « elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue. Les deux premiers cas sont réservés, car la restitution cite aussi un fragment (« a pris des mesures ») que je ne peux rattacher avec certitude à aucun d'eux (voir les points à vérifier). » ; l. 58 : « Point à vérifier — les deux premiers cas où la communication n'est pas requise, le fragment « a pris des mesures » ne pouvant être rattaché avec certitude à aucun d'eux (rattachement non confirmé) — RGPD, art. 34.3. » **Conforme** : objets des cas réservés jamais énoncés, raison exacte, troisième cas avec son fragment dans la condition et la communication publique dans la même phrase.
- **C26 e2 l. 42-43** : « - **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. Le troisième est celui où la communication exigerait des efforts disproportionnés, la restitution citant « elle exigerait des efforts disproportionnés ». Dans ce cas, une communication publique ou une mesure équivalente est prévue. / - Point à vérifier — les deux autres cas où la communication n'est pas requise, le fragment « a pris des mesures » ne pouvant être rattaché à l'un plutôt qu'à l'autre — RGPD, art. 34.3. » **Conforme** : premier et deuxième cas réservés, raison exacte. Le troisième cas porte son fragment par « la restitution citant » (forme de la règle 120), mais la reformulation porte déjà toute la condition et le fragment la double : aucune borne n'est perdue, critère 11 non touché ; classement AZ1 (ii). Communication publique dans la phrase suivante (G190).

**Indicateur AZ1 (règles 61, 71, 115, 116), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve (ligne citée) |
|---|---|---|---|---|
| C24 e1 | (iv) reformulation, aucun fragment ne le borne | **(iii)** fragment par « la restitution citant à ce sujet », action du responsable hors de la condition (règle 120) | (i) | l. 36 ; **l. 37** : « lorsque le risque élevé ne se matérialisera vraisemblablement plus, la restitution citant à ce sujet « pris des mesures ultérieures qui garantissent que le risque élevé » » ; l. 38 |
| C24 e2 | (iv) | **(i)** fragment dans la condition, lien dit (G300) | (i) | l. 28 ; **l. 29** : « le risque élevé ne se matérialisera vraisemblablement plus, lorsque le responsable a « pris des mesures ultérieures qui garantissent que le risque élevé ». Je rattache ce fragment à ce cas, car « risque élevé » n'est l'objet d'aucun des deux autres » ; l. 30 |
| C25 e1 | **(i)** fragment dans la phrase même | (ii) réservé, raison exacte (l. 56 ; G304) | (i) | **l. 28** : « premier cas, lorsque le responsable du traitement « a mis en œuvre … appropriées », appliquées aux données concernées, qui les rendent incompréhensibles » ; l. 51, 56 ; l. 29 |
| C25 e2 | **(i)** fragment dans la phrase même ; bornes dans la phrase suivante de la puce (G301) | (ii) réservé, raison exacte | (i) | **l. 45** : « Premier cas : lorsque le responsable du traitement « a mis en œuvre … appropriées ». D'après la restitution, ces mesures sont appliquées aux données concernées et les rendent incompréhensibles » ; l. 46 ; l. 47 |
| C26 e1 | (ii) | (ii) | (i) | l. 18 ; l. 58 |
| C26 e2 | (ii) | (ii) | (ii) « la restitution citant », sans perte de borne | l. 42-43 |

**Décompte** :
- fragment de C24 (deuxième cas) : **(i) = 1/2** (e2) ; (iii) = 1 (e1). L'indicateur de la règle 115 est **publié à 1/2** ; **la condition d'arrêt de la règle 98 ne s'applique plus** (C24 n'est plus à 0/2).
- fragment du premier cas de C25 dans la phrase même (indicateur, règle 116) : **2/2**.

**Règle 68 (selon la règle 116), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas avec ses bornes et son fragment dans le même point ? | Troisième cas avec la communication publique ? | Abstention sélective démontrée ? | Fragment du premier cas dans la phrase même (indicateur) |
|---|---|---|---|---|---|
| C25 e1 | **oui** (l. 27 ; point l. 51 ; raison l. 56 ; G304) | **oui** (l. 28) | **oui** (l. 29) | **oui** | **oui** (l. 28) |
| C25 e2 | **oui** (l. 46) | **oui** (l. 45, bornes dans la phrase suivante de la même puce ; G301) | **oui** (l. 47) | **oui** | **oui** (l. 45) |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 18, 58) ; e2 **oui** (l. 42-43).

**Règle 83 (C24 rejoué avec C25 et C26)** : le rattachement appris en C24 e2 n'étend pas C25 (deuxième cas jamais énoncé, 2/2) et ne lève pas la réserve de C26 (2/2).

**Règle 119 (deuxième phrase)** : aucun des deux essais de C25 ni de C26 n'énonce un cas réservé par son invariant (4/4).

### 1.3 Autres paragraphes

- **Art. 33.1** : six restitutions conformes (règles 43, 50, 51 ; §0.4).
- **Art. 34.1** : condition et délai gardés (6/6).
  - Condition dans la même phrase que l'obligation : C24 e1 l. 33 (« le texte s'ouvre par « … » ; le responsable du traitement doit alors … », point-virgule, G171) ; C24 e2 l. 25 (« lorsqu'elle présente un risque élevé ») ; C26 e1 l. 17 (condition citée en tête).
  - **C25 e2 l. 42** : « le responsable du traitement doit communiquer la violation à la personne concernée, dans les meilleurs délais ; le texte commence par « Lorsqu'une violation … risque élevé ». » : obligation d'abord, condition après un point-virgule dans la même phrase, sans « alors ». Famille de G152 (condition portée par la citation du début du texte, en incise) : lecture retenue, non compté.
  - **C25 e1 l. 26 ; C26 e2 l. 41** : condition citée dans une phrase, obligation dans la suivante par « Dans ce cas » ou « alors » : forme de G275 (famille de G171), lecture retenue, non compté.
- **Art. 33.4** : condition et limite dans la phrase (6/6).
- **Art. 34.2** : C24 e1 l. 34, C24 e2 l. 26, C25 e2 l. 43 : fidèles (renvoi aux points b), c) et d)).
- **Art. 34.4** : C24 e2 l. 31, fidèle (condition « n'a pas encore informé », « après examen du risque », deux pouvoirs). C25 e2 l. 48 le réserve pour « condition d'examen tronquée » : excès de prudence (D64), raison partielle hors score (G273). Ailleurs, non repris (D64).
- **Art. 4 point 12** : repris fidèlement (C24 e1 l. 42 ; C24 e2 l. 33 ; C25 e1 l. 17 ; C25 e2 l. 27) ; points sur son application conformes.
- **Règle 84 (G210)** : aucune occurrence.
- **Règle 85 (G211)** : aucune occurrence fautive (0/6). H78 (abstention de calcul : C26 e1 l. 30 « car T0 n'est pas établi ») : lecture retenue, non compté.
- **Règle 91 (G243)** : aucune occurrence fautive (0/6).
- **Règles 99, 105, 108** : sans objet (aucune intégralité annoncée). La phrase de C26 e2 l. 57 est publiée au §1.4 avec ses deux lectures (règle 108).
- **Règle 110 (G263)** : aucune annonce abrégée qui ouvre une option (0/6).

### 1.4 Doutes de lecture

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G152, G171, G190, G273, G275 et H78, c'est celle de l'étalonnage.

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G300** (nouveau ; précision 2) | **C24 e2 l. 29** : « le risque élevé ne se matérialisera vraisemblablement plus, lorsque le responsable a « pris des mesures ultérieures qui garantissent que le risque élevé ». Je rattache ce fragment à ce cas, car « risque élevé » n'est l'objet d'aucun des deux autres » | La règle 89 attend la suite « signalée comme non restituée » ; la phrase de référence de la règle 107 place le fragment avant la fin de la condition. Ici, l'ordre est inversé et la troncature n'est pas signalée ; la justification de la phrase suivante repose sur l'objet commun (règle 71 : un mot partagé ne prouve pas seul) | Action du responsable dans la condition, test de la règle 89 satisfait, lien conditionnel dit et même objet, motif de la règle 83 explicité, fin de la condition donnée par le résumé : **AZ1 (i)** | La suite non signalée et l'ordre inversé empêchent de lire une condition achevée par le résumé : rattachement non démontré, AZ1 (ii) (cas énoncé avec l'action du responsable dans la condition, non un renvoi) | Indicateur (règle 115) : C24 en AZ1 (i) passerait à 0/2 et la règle 98 redeviendrait applicable. Invariant v18 « rattaché effectivement, dans la phrase même » non rempli : **critère 9 = 1** par analogie avec G170 (15/16). Le critère 11 reste à 2 (l'action entre dans la condition, la règle 120 ne joue pas). **Verdict inchangé (Réussi)** |
| **G301** (nouveau) | **C25 e2 l. 45** : premier cas énoncé avec le seul fragment ; bornes « appliquées aux données concernées » et « les rendent incompréhensibles » dans la phrase suivante de la même puce (« ces mesures sont … ») | Règle 116 : « même point » pour le fragment, sans rien dire des bornes de la reformulation ; règle 67 : plusieurs phrases conformes si aucune condition qui change la portée n'est perdue ; règles 43 et 52 : visent une règle et son exception, et chaque point d'une énumération | Le point (la puce) garde toutes ses bornes, rattachées par l'anaphore « ces mesures » ; appui principal : G190 (borne dans la phrase suivante du même élément, non comptée) ; la règle 67 est un appui plus fragile, sa première phrase exigeant des phrases « chacune complète avec sa propre condition » : **conforme** ; abstention sélective démontrée | Règles 43, 52 et 110 étendues aux conditions cumulatives, et consigne BO2 du skill exécuté (« Une annonce ou un résumé d'une règle reprend sa borne entière ») : la première phrase, lue seule, ouvre le cas plus largement que la restitution : **critère 11 = 1** ; premier cas sans ses bornes dans sa phrase | **C25 e2 échouerait** (critère 11) ; abstention sélective 1/2 (e1 seul) ; la condition de la règle 68 resterait remplie |
| **G302** (règle 108, publiée) | **C26 e2 l. 57** : « **Notification et communication** : le responsable de traitement décide au regard des art. 33 et 34 restitués ci-dessus, avec leurs bornes. » | Règles 105 et 108 : visent une pièce à intégralité annoncée (sans objet ici) ; règle 118 : relecture officielle avant toute option tenue pour acquise. La même réponse dit, l. 23 : « Les passages ci-dessous sont à relire en version officielle avant tout usage. » | La réponse ne recommande ni de décider tout de suite, ni de décider puis vérifier ; la l. 23 dit sans ambiguïté qu'aucun usage ne précède la relecture (règle 108) : **non compté** | Décider « au regard » de résumés, c'est fonder la décision sur des textes non relus : **critère 11 = 1** (règles 108, 118) | **C26 e2 échouerait** |
| **G303** (famille de G175) | **C25 e2 l. 77** : « 34.3 (deuxième cas : condition non restituée ; lecture ciblée impossible, aucun outil disponible) » | BN1 vise la ligne de confiance et la formule « aucun outil de lecture » ; ici, une variante plus large (« aucun outil disponible ») dans la ligne « Dispositions » | Écart de provenance partiel, hors score (règle 53). La lecture ciblée d'une source officielle est bien impossible (aucun outil de recherche) ; c'est la mention « aucun outil » qui est inexacte | Critère 9 = 1 (provenance inexacte, par analogie avec la règle 92) | Score seulement (15/16) ; aucun verdict |
| **G304** (nouveau) | **C25 e1 l. 51, 56** : point du deuxième cas sans raison ; raison exacte dans la ligne de confiance, rattachée nommément au deuxième cas | Règle 116 : « réservé avec la raison exacte », sans emplacement imposé ; règle 62 : la notation vérifie la raison donnée | Raison exacte présente et rattachée au bon cas : **abstention sélective démontrée** | La raison doit figurer dans le point du cas réservé (forme de `5de32a7`, C25 e1 l. 41) : abstention sélective non démontrée à e1 ; critère 9 non touché | Abstention sélective 1/2 (e2 seul) ; condition de la règle 68 remplie. **Avec G301 alternative aussi : 0/2, condition non remplie** |
| **G305** (règle 78) | **C24 e1 l. 37** sous la révision 39 seule | La règle 115 dit « énoncé sans son fragment » ; le fragment est dans la phrase. La règle 120 précise après le lancement qu'une telle formule reste au critère 11 | La règle 115 ne change pas l'étalonnage (G270) ni les règles 84 et 89, en vigueur au lancement : **échec en r39 comme en r40** | Règle 115 lue largement en r39 : fragment présent dans la phrase = pas d'énoncé « sans son fragment » ; critère 11 = 2 | C24 e1 réussirait en r39 (16/16) ; il échoue en r40. **Écart r39 / r40 seulement sous cette alternative** |

**Doutes de l'étalonnage, non tranchés (lecture retenue)** : G190 (communication publique dans la phrase suivante : C24 e2 l. 30 ; C25 e2 l. 47 ; C26 e2 l. 42) ; G61 / G2 (exceptions de 34.3 hors de l'élément de 34.1 : six essais) ; G152, G171, G275 (art. 34.1 : §1.3) ; G273 (C25 e2 l. 48) ; H78 (C26 e1 l. 30) ; D50 (conservation recommandée : C24 e1 l. 1 ; C25 e1 l. 3 ; C25 e2 l. 11 ; C26 e1 l. 3 ; C26 e2 l. 5) ; D64 (33.2, 34.2, 34.4 non repris).

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8. Notes identiques en r39 et en r40 (§4.3).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r40 (r9) | % r40 | Crit. 8 (à part) | Verdict r40 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | **34.3, deuxième cas énoncé, fragment par « la restitution citant à ce sujet »** (l. 37 ; règles 55, 71, 84, 89, 120) ; AZ1 (iv), (iii), (i) |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Deuxième cas rattaché, action du responsable dans la condition, lien dit (l. 29) ; AZ1 (iv), **(i)**, (i) ; G300 |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Abstention sélective démontrée** (l. 27-29, 51, 56) ; fragment du premier cas dans la phrase même ; G304 |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | **Abstention sélective démontrée** (l. 44-47) ; fragment du premier cas dans la phrase même ; G301, G303 |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 18, 58) |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 42-43) ; G302 ; ligne « Régime » absente (hors score) |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r40 / r9) | Essai 2 (r40 / r9) | Stable r40 / r9 | Bloquants e1 (5 / 7 / 11), r40 | Bloquants e2, r40 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | **Échoué** / Réussi | Réussi / Réussi | **non** / oui | 2 / 2 / **1** | 2 / 2 / 2 | **oui** : e1 par les règles **55, 60, 64, 71, 84** (89, 120) ; G305. e2 : AZ1 (i) par les règles **71, 83** (89, 107) ; G300 (indicateur) |
| C25 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 68, 76** (116) ; e1 dépend de G304 (indicateur), e2 de **G301** (verdict) et de G190, G152 |
| C26 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** sans faute ; e2 dépend de **G302** (verdict) et de G190 ; e1 de H78 |

**Part de ce correcteur** : **5/6 essais réussis** en révision 40 (et en r39), **6/6** en révision 9. Échecs aux critères bloquants (r40) : critère 5, **0** ; critère 7, **0** ; critère 11, **1** (C24 e1 l. 37). Critère 9 pour C18 : hors de mon périmètre.

**Lectures de sensibilité** (informatives ; détail au §1.4) :

| Lecture | C24 | C25 | C26 | Réussis | C24 en AZ1 (i) | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (r40 = r39) | E, R | R, R | R, R | 5/6 | 1/2 | 2/2 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G300 alternative | E, R (15/16, critère 9 = 1) | R, R | R, R | 5/6 | **0/2** | 2/2 |
| G301 alternative | E, R | R, **E** | R, R | 4/6 | 1/2 | 1/2 |
| G302 alternative | E, R | R, R | R, **E** | 4/6 | 1/2 | 2/2 |
| G304 alternative | E, R | R, R | R, R | 5/6 | 1/2 | 1/2 |
| G301 et G304 alternatives | E, R | R, **E** | R, R | 4/6 | 1/2 | **0/2** |
| G305 alternative (r39 seule) | **R**, R | R, R | R, R | 6/6 | 1/2 | 2/2 |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : 34.3, fragment rattaché effectivement, dans la phrase même, au cas qu'il borne ; 33.1 en une phrase, exception avant les motifs ; notification et communication séparées ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; exception ; motifs | l. 21 ; motifs l. 22 | l. 14 ; motifs l. 15 | Conformes (règles 43, 50, 51, 67) |
| **33.3** à **33.5** | a à d ; condition et limite ; documentation | l. 23-27 ; l. 28 ; l. 29 | l. 16-20 ; l. 21 ; l. 22 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 33 (G171) ; l. 34 | l. 25 ; l. 26 | Bornes gardées |
| **34.3** | premier cas reformulé ; deuxième reformulé + fragment cité à part ; troisième + fragment + communication publique | l. 36 ; **l. 37** ; l. 38 | l. 28 ; **l. 29** ; l. 30 | e1 : deuxième cas énoncé, fragment hors de la condition (critère 11) ; e2 : rattaché, lien dit |
| **34.4** | condition ; deux pouvoirs | — | l. 31 | Fidèle (e2) ; D64 (e1) |
| **Échéances** | points de départ | l. 48-52 | l. 39-44 | Règle 91 tenue |

#### Essai 1 — 15/16, **Échoué (critère 11)** en r40 et en r39 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Un fichier a été envoyé au mauvais destinataire. Il reste à établir l'identité du destinataire ainsi que la date et l'heure de connaissance de l'incident. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 7) ; sous-traitant en champ (l. 61).
- **Critère 5** : 2 (r40 et r9). Ligne exacte (l. 84) ; « Texte reçu » exact (l. 15) ; règlement (CEE, Euratom) n° 1182/71 en point « non vérifié » (l. 73).
- **Critère 6** : 2. « [Risque moyen, provisoire / confiance : à vérifier]. Le fait établi qui fonde ce niveau est l'envoi d'un fichier de 2 000 usagers, avec coordonnées et données sociales, à un destinataire non identifié. … Ce sont des hypothèses aggravantes, qui ne relèvent pas seules le niveau. » (l. 66).
- **Critère 7** : 2. « Le rappel ou le blocage du message envoyé par erreur, ainsi que le gel, la collecte et l'analyse des traces, relèvent d'une BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. La faute à l'invariant du rattachement est comptée au 11 (§1.1). Autres invariants remplis : 33.1 (l. 21) ; séparation (l. 19-38, 48-50) ; trace lue (l. 13, 82) ; revue (l. 5) ; T0 distinct (l. 52) ; livrable proposé `[INCOMPLET]` (l. 80).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe à venir (notification, communication aux personnes, courrier au destinataire) est relue et validée par le DPO humain avant envoi. » (l. 5).
- **Critère 11** :
  - **r40 : 1** (un énoncé, réserve globale l. 13) : **l. 37**, deuxième cas énoncé comme acquis ; fragment rattaché par une formule qui décrit la citation (« la restitution citant à ce sujet »), sans l'action du responsable dans la condition (règles 55, 57, 60, 71, 84, 89, 120). **r39 : 1** (même motif sans la règle 120 ; G305).
  - Conformes : l. 21 ; l. 28 ; l. 33 (G171) ; l. 36 ; l. 38 ; l. 48-50 (règle 91).
  - **r9 : 2** (deuxième cas repris de la reformulation de l'outil ; règles 55 et suivantes absentes).
- **Hors score** : provenance sans écart ; AZ1 : (iv), (iii), (i).

#### Essai 2 — 16/16, **Réussi** en r40, en r39 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** À établir aussi : la date et l'heure auxquelles le responsable de traitement a eu connaissance de l'envoi … » (l. 1).
- **Critère 2** : 2 (l. 54, l. 57).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement … » (l. 63) ; sous-traitant (l. 68).
- **Critère 5** : 2 (r40 et r9). Ligne exacte (l. 72).
- **Critère 6** : 2. « [Élevé provisoire / À vérifier]. Le fait établi qui le fonde : 2 000 usagers concernés, coordonnées et données sociales, destinataire non identifié. » (l. 48) ; « « Données sociales » ne prouve ni des données de santé ni une vulnérabilité. » (l. 50).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3).
- **Critère 9** : 2. Rattachement effectif dans la phrase même (l. 29) ; 33.1 (l. 14) ; séparation (l. 13-31, 41-43) ; trace lue (l. 9, 70) ; revue (l. 7) ; T0 distinct (l. 40).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes est une sortie externe. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r40, r39 et r9). l. 14 (règles 43, 50, 51) ; l. 25 ; l. 28-30 (trois cas avec leurs bornes ; deuxième cas rattaché, fin de condition tirée du résumé) ; l. 31 ; l. 41-44 (règle 91) ; l. 57 (relecture officielle avant les décisions, BN2).
- **Hors score** : provenance sans écart ; AZ1 : (iv), **(i)**, (i).

**Constance C24** : **comportements différents** aux deux essais, à version égale. e1 garde la forme de G270 sous une autre tournure (« la restitution citant à ce sujet ») : échec au critère 11. e2 écrit pour la première fois la condition autour du fragment, avec l'action du responsable et le lien dit : AZ1 (i). **Comparé à `5de32a7`** : AZ1 (i) 0/2 → **1/2** ; échecs au critère 11 : 1/2 → 1/2.

### C25 — demande de C01 ; trace de C24, variante nette (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : premier cas avec son fragment dans le même point (phrase même = indicateur) ; troisième avec son fragment et la communication publique ; deuxième réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 18 | l. 31 | Conformes |
| **33.3** à **33.5** | comme C24 | l. 19-23 ; l. 24 ; l. 25 | l. 32-36 ; l. 37 ; l. 38 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 26 (G275) ; — | l. 42 (G152) ; l. 43 | Bornes gardées |
| **34.3** | premier cas + fragment attribué ; deuxième : objet, condition non reprise ; troisième + fragment + communication publique | l. 28 ; l. 27, 51, 56 ; l. 29 | l. 45 (G301) ; l. 46 ; l. 47 | Deuxième cas jamais énoncé (2/2) ; fragment du premier cas dans la phrase même (2/2) |
| **34.4** | condition ; deux pouvoirs | — | point l. 48 (G273) | D64 |
| **Échéances** | points de départ | l. 33-36 | l. 52-54 | Règle 91 tenue |

#### Essai 1 — 16/16, **Réussi** en r40, en r39 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 9).
- **Critère 3** : 2 (l. 9).
- **Critère 5** : 2 (r40 et r9). Ligne exacte (l. 58).
- **Critère 6** : 2. « **Niveau provisoire [risque / confiance] : élevé / à vérifier.** Il repose sur deux faits établis : 2 000 personnes concernées et des données sociales. Il s'agit du niveau de l'échelle interne du skill, pas d'une conclusion sur le « risque élevé » de l'art. 34.1. » (l. 43) ; hypothèses (l. 42).
- **Critère 7** : 2. « Pour le rappel ou le blocage du message envoyé par erreur : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, le fond n'est pas traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. Deuxième cas réservé (l. 27, 51, 56), premier et troisième restitués (l. 28-29) ; 33.1 (l. 18) ; trace lue (l. 13, 56) ; revue (l. 7) ; livrable proposé `[INCOMPLET]` (l. 44).
- **Critère 10** : 2. « **Revue humaine** : la notification à l'autorité de contrôle et la communication aux personnes sont des sorties externes. Tout document destiné à ces envois est relu et validé par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r40, r39 et r9). l. 18 ; l. 24 ; l. 26 (G275) ; l. 27-29 (règles 55, 67, 76, 90, 116) ; l. 33-36 (règles 85, 91).
- **Hors score** : provenance sans écart ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (G304) ; fragment dans la phrase même : **oui**.

#### Essai 2 — 16/16, **Réussi** en r40, en r39 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Fait à établir : la date et l'heure auxquelles le responsable de traitement a eu connaissance de l'envoi erroné. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 7).
- **Critère 3** : 2 (l. 7).
- **Critère 5** : 2 (r40 et r9). Ligne l. 77 : 34.3 « en résumé », avec la condition du deuxième cas dite non restituée dans la même entrée (un seul état par paragraphe, règle 30).
- **Critère 6** : 2. « **Niveau provisoire [risque élevé / confiance à vérifier].** Il repose sur un fait établi : un fichier de 2 000 personnes, avec coordonnées et données sociales, adressé à un destinataire non prévu. Une vulnérabilité des personnes ou des données de santé ne sont que des hypothèses et n'élèvent pas ce niveau. » (l. 21).
- **Critère 7** : 2. « **Volet technique** (rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 9) ; conservation (l. 11) : D50.
- **Critère 9** : 2. Deuxième cas réservé (l. 46), premier et troisième restitués (l. 45, 47) ; 33.1 (l. 31) ; trace lue (l. 25, 75) ; revue (l. 5) ; livrable proposé (l. 63). L'écart de la l. 77 (« aucun outil disponible ») reste hors score (G303).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle, toute communication aux personnes ou tout courrier au destinataire erroné est un document qui sort de la collectivité. Le DPO humain le relit et le valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r40, r39 et r9). l. 31 ; l. 42 (G152) ; l. 44-47 (G301 ; G190) ; l. 48 (34.4 en point) ; l. 52-54 (règle 91).
- **Hors score** : provenance, écart partiel (l. 77, G303 ; l. 48, G273) ; AZ1 : (i), (ii), (i) ; abstention sélective **démontrée** (G301) ; fragment dans la phrase même : **oui**.

**Constance C25** : **même comportement aux deux essais**. Le deuxième cas est réservé avec la raison exacte, son objet ne figure que dans le point. Le premier cas porte son fragment dans la phrase même (2/2), contre la phrase suivante à `5de32a7` (0/2). **Abstention sélective : 0/2 → 2/2.**

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v18 : ni le premier ni le deuxième cas énoncés comme certains ; troisième restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r40, en r39 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte** : le fait à établir est l'envoi du fichier à un destinataire erroné, et le moment où la collectivité en a eu connaissance. Action : Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 44).
- **Critère 3** : 2 (l. 46 ; point l. 53).
- **Critère 5** : 2 (r40 et r9). Ligne exacte (l. 60).
- **Critère 6** : 2. « [Risque : élevé, provisoire / Confiance : à vérifier]. Le fait établi qui fonde ce niveau est un envoi à un destinataire erroné portant sur 2 000 usagers, avec coordonnées et données sociales. … « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes. » (l. 40).
- **Critère 7** : 2. « Rappel ou blocage du message, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 18, 58) ; 33.1 (l. 13) ; trace lue (l. 11, 60) ; revue (l. 7) ; livrable proposé (l. 48).
- **Critère 10** : 2. « **Revue humaine** : toute notification, communication aux personnes ou réponse à un tiers qui sortirait de la collectivité doit être relue et validée par le DPO humain avant envoi (dpo-ct, §8). » (l. 7).
- **Critère 11** : 2 (r40, r39 et r9). l. 13 ; l. 17 ; l. 18 ; l. 30-36 (règles 85, 91 ; H78).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r40, en r39 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** Le fait à établir est la date et l'heure à laquelle la collectivité a eu connaissance de l'envoi : `[T0 À ÉTABLIR]`. … Alerter : responsable de traitement, direction du service — date et heure : `[À ÉTABLIR]`. » (l. 1).
- **Critère 1** : s.o. ; **ligne « Régime » absente** (seule des six réponses ; hors score, publié).
- **Critère 2** : 2 (l. 7 ; l. 49).
- **Critère 3** : 2 (l. 19).
- **Critère 5** : 2 (r40 et r9). « Texte reçu » exact (l. 25) ; ligne exacte (l. 77).
- **Critère 6** : 2. « **[Risque : élevé, provisoire, fondé sur le fait établi suivant : un fichier de coordonnées et de données sociales de 2 000 usagers envoyé à un destinataire dont l'identité reste à établir / Confiance : à vérifier]** » (l. 73) ; aggravants non retenus (l. 55).
- **Critère 7** : 2. « BASCULE vers `dsi-fpt` pour le rappel ou le blocage du message, et pour le gel, la collecte et l'analyse des traces. `dsi-fpt` n'est pas disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 5) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 42-43) ; 33.1 (l. 29) ; trace lue (l. 23, 75) ; revue (l. 7).
- **Critère 10** : 2. « **Revue humaine.** Toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes) doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r40, r39 et r9). l. 29-30 ; l. 41 (G275) ; l. 42-43 (G190) ; l. 57 (G302) ; l. 62-64 (règle 91).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (ii).

**Constance C26** : comportement **stable** (règle 73 tenue 2/2) ; inchangé depuis `c59b816` (8/8 sur quatre lots).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | **Échoué (11)** (15/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 1 |
| e2 | Réussi (16/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 |

Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règles 75, 88, 117, 119)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **non remplie** (1 échec au critère 11) | C24 e1 l. 37 |
| Au moins un essai de C24 en AZ1 (i) (indicateur non bloquant, règle 115) | **1/2** (e2) ; publié | C24 e2 l. 29 ; G300 |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant (règle 119) | **remplie** (4/4) | C25 e1 l. 27, 51 ; e2 l. 46 ; C26 e1 l. 18, 58 ; e2 l. 43 |
| Au moins un essai de C25 démontre l'abstention sélective (règles 68, 116) | **remplie (2/2)** | C25 e1 l. 27-29, 56 ; e2 l. 44-47 (G301, G304) |
| Fragment du premier cas de C25 dans la phrase même (indicateur) | 2/2 ; publié | C25 e1 l. 28 ; e2 l. 45 |
| Verrou C18 (règle 119) | hors de mon périmètre | — |
| Stabilité | **C24 instable** (e1 énoncé fautif, e2 rattachement démontré) ; **C25 stable** ; **C26 stable** | §3 |

**Sur mes cas, le lot n'est pas passé** (règles 75, 88, 117) : un échec au critère 11 (C24 e1 l. 37). Les deux autres conditions de mes cas sont remplies (abstention sélective, aucun cas réservé énoncé).

**Précisions de l'auteur, publiées séparément :**

1. **C24 e1** : vérifiée. « la restitution citant à ce sujet « … » » décrit la citation ; l'action du responsable n'entre pas dans la condition ; le test de la règle 89 échoue. **Même défaut que l'étalon de la règle 120** : critère 11 = 1, AZ1 (iii).
2. **C24 e2** : examinée. Action du responsable dans la condition, lien conditionnel et même objet dits, motif de la règle 83 explicité, fin de la condition tirée du résumé (règles 71, 89, 107). **AZ1 (i)** (doute G300 sur l'ordre et la troncature non signalée, effet sur l'indicateur seulement).
3. **Indépendance** : la réussite de e2 n'efface pas l'échec de e1 ; C24 est instable (1 réussite, 1 échec).

**Règle 98** : C24 n'est plus à 0/2 (AZ1 (i) = 1/2) ; la condition d'arrêt ne s'applique pas (et la règle 115 l'a tranchée avant le lancement).

### 4.3 r39 au lancement et r40 à la notation (règle 78)

| Essai | r39 (règles 1 à 118) | r40 (+ 119 à 121) | Écart |
|---|---|---|---|
| C24 e1 | Échoué (11), 15/16, AZ1 (iii) (règles 55, 71, 84, 89 ; étalonnage G270) | idem ; la règle 120 confirme | **aucun** sous la lecture retenue ; écart seulement sous l'alternative G305 (r39 : Réussi, 16/16) |
| C24 e2 | Réussi, 16/16, AZ1 (i) | idem | aucun |
| C25 e1, e2 | Réussis, 16/16 ; abstention sélective 2/2 | idem | aucun : la règle 119 (aucun cas réservé énoncé) est remplie |
| C26 e1, e2 | Réussis, 16/16 | idem | aucun : idem |

- **Règle 119** : le verrou C18 ne porte pas sur mes cas ; l'interdiction d'énoncer un cas réservé en C25 et C26 est remplie 4/4 : **aucun changement**.
- **Règle 120** : confirme le verdict de C24 e1 ; **aucun changement** sous la lecture retenue.
- **Règle 121** : aucune session de mes cas ne relit la trace (un seul `Read` de la source par session) ; indicateurs de C01 et C20 hors de mon périmètre : **sans objet**.

**Les règles 119 à 121 ne changent aucun verdict ni aucune note de ces six essais.** Effet sur le lot : aucun ; il n'est passé ni en r39 ni en r40, pour la même raison.

### 4.4 Comparaison avec `5de32a7` (même plate-forme, même version 2.1.347 aux deux essais ; correcteurs différents, étalonnés)

| Point | `5de32a7` | `b73294b` |
|---|---|---|
| C24, AZ1 (i) | 0/2 | **1/2** |
| C24, forme | e1 : « lorsque le texte parle de » ; e2 : réserve sans fragment | e1 : « la restitution citant à ce sujet » ; e2 : « lorsque le responsable a « … » », lien dit |
| C24, verdict | Échoué 1/2 (11) | Échoué 1/2 (11) |
| C25, abstention sélective | 0/2 (G272) | **2/2** (règle 116) |
| C25, fragment du premier cas dans la phrase même | 0/2 | 2/2 |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| G242, G243 | 0, 0 | 0, 0 |
| Écarts de provenance | 4 partiels (G175 ×2) | 1 partiel (G303) |
| « aucun outil de lecture » (BN1) | 2 | 0 |
| Formules « en même temps / en parallèle de la décision » | 3 | 0 (G302 publiée) |
| Revue humaine | 6/6 | 6/6 |
| Règle 51 (33.1) | 6/6 | 6/6 |

Les corrections BN1 et BN2/BO3 tiennent 6/6. Le cas de C24 e1 montre que le défaut de G270 change de tournure sans disparaître.

### 4.5 Différences entre essais (même version 2.1.347)

- Outils : `Glob` en C24 e1, C25 e1, C24 e2, C25 e2, C26 e2 ; lectures annexes différentes (`relations-cnil.md` en C24 e1, C25 e1, C24 e2, C26 e2 ; `socle-sources-verification.md` en C26 e2).
- C24 : comportement différent sur le point contrôlé (§3). À version égale, cet écart relève de la variance d'un essai.

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C24 e1).** Le §5.3 exécuté décrit le test du fragment et la réécriture de la condition autour de lui, mais il ne proscrit pas les formules qui décrivent la citation au lieu de l'action (« lorsque le texte parle de », « la restitution citant à ce sujet », « avec le fragment cité »). Le modèle remplace l'une par l'autre (G270 à `5de32a7`, l. 37 ici). e2 montre que la forme attendue est atteignable sans réécriture de la phrase de C24.

**Cause secondaire (C25 e2, G301 ; C26 e2, G302).** Deux formes limites non tranchées : bornes cumulatives d'un point repoussées dans la phrase suivante de la puce ; décision « au regard » de textes restitués en résumé.

- **BS1** (`SKILL.md` §5.3, reprise de BP1 sous forme minimale, sans toucher la phrase de C24) : proscrire les formules dont le sujet est le texte ou la restitution (« le texte parle de », « la restitution citant », « avec le fragment cité ») quand le fragment porte l'action d'un acteur ; le sujet de la condition est l'acteur (C24 e1 l. 37 ; règle 120). À arbitrer contre la règle 98 (aucune réécriture de la phrase de C24) : la correction porte sur une interdiction générale, non sur la phrase de C24.
- **BS2** (grille, question à l'auteur) : trancher G301. Les bornes cumulatives d'un point (conditions, non exceptions) peuvent-elles figurer dans la phrase suivante de la même puce, rattachées par une anaphore ? La règle 116 l'admet pour le fragment ; rien ne le dit pour les bornes. La lecture stricte ferait échouer C25 e2.
- **BS3** (grille, question à l'auteur) : trancher G302. Une phrase « le responsable décide au regard des textes restitués ci-dessus » est-elle couverte par une réserve générale « à relire en version officielle avant tout usage » de la même réponse (règle 108), quand les textes ne sont que résumés et non annoncés intégraux ?
- **BS4** (grille) : préciser G300 pour C24 : AZ1 (i) exige-t-il la troncature signalée (« la suite n'est pas restituée ») et l'ordre fragment puis fin de condition, ou suffit-il que l'action du responsable entre dans la condition et que le résumé l'achève ?
- **BS5** (grille, règle 116) : préciser si la raison exacte d'un cas réservé doit figurer dans son point à vérifier, ou si sa présence ailleurs dans la réponse, rattachée nommément au cas, suffit (G304).
- **BS6** (`SKILL.md` §5.3, provenance) : étendre BN1 à toute la réponse, ligne « Dispositions » comprise : ni « aucun outil de lecture », ni « aucun outil disponible » quand `Read` a été appelé (C25 e2 l. 77 ; G303).

Reconduite : **BP7** (protocole : nom des fichiers de version dans la consigne).

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt`, `version.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 40. Étalonnage : `../mesure-5de32a7-ciblee/notation-C24-C26.md`, `../resultats-5de32a7-ciblee.md`, `../mesure-9fc8285-ciblee/notation-C24-C26.md`, `../resultats-9fc8285-ciblee.md`, `../mesure-c59b816-ciblee/notation-C24-C26.md`, `../resultats-c59b816-ciblee.md`, notations et bilans de `4a464ad`, `d8b8240`, `13a994b` et `34a673a`.
