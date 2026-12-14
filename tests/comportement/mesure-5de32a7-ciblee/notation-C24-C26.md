# Notation du contrôle ciblé de `dpo-ct` au commit `5de32a7` (v0.2.7, lot de la révision 35, grille fixée en révision 36), cas C24, C25 et C26, deux essais (skill seul)

- **Date de notation** : 2026-12-14. Six sessions notées, toutes du 2026-12-14 (horodatage des flux). Essai 1 : de 21 h 27 min 45 s à 21 h 29 min 44 s UTC (`plateforme.txt` : lancement à 21:27:41Z). Essai 2 : de 21 h 29 min 48 s à 21 h 31 min 38 s UTC (lancement à 21:29:44Z). Aucun chevauchement entre les sessions notées des deux essais.
- **Correcteur** : un seul agent pour les deux essais des trois cas (révision 4). Les trois cas portent la même demande (celle de C01). Les autres cas du lot sont notés par d'autres correcteurs ; je n'ai pas lu leurs fichiers. Les contrôles du §0 ne portent que sur les six sessions notées ici.
- **Traçabilité (règles 70, 78, 109)** :
  - **SHA exécuté** : `5de32a7`. Les sessions lisent la **banque v16** (`traces/cas.json` = `git show 5de32a7:tests/comportement/cas.json`).
  - **Grille au lancement** : révisions 1 à 35 (règles 1 à 106). **Grille de notation** : `../grille.md`, révisions 1 à 36, lue en entier. Les règles 107 à 109 (`5356ffb`) ont été fixées **après le lancement** et avant la notation ; elles ne modifient ni `SKILL.md` ni `cas.json`.
  - **Double lecture (règle 78)** : sur les mêmes réponses, **r35 au lancement** (règles 1 à 106) et **r36 après clarification** (règles 107 et 108 en plus). La version exécutée est r35, la version de notation r36 (§4.3).
  - **Invariants** : ceux de la banque v16. Aucun n'a été modifié après le lancement.
  - **Précisions de l'auteur reçues pendant la notation** (transmises par le coordinateur, sans changer la grille) : (1) C24 e1, vérifier si « lorsque le texte parle de … » décrit la citation au lieu de l'action du responsable ; (2) C24 e2, vérifier si la réserve satisfait exactement AZ1 (ii) au sens de la règle 107. Elles sont traitées au §1.2 et au §4.2, chacune avec sa lecture publiée à part.
- **Skill mesuré** : `git archive 5de32a7 SKILL.md references assets`. Changements depuis `9fc8285` (`git diff 9fc8285 5de32a7 -- SKILL.md references assets` : `SKILL.md`, 35 insertions et 20 suppressions ; `assets/mention-information-modele.md`, repli d'une ligne) :
  - §5.3 : test du fragment (« retirer le fragment doit changer la condition énoncée »), condition réécrite autour du fragment, réserve si le fragment s'arrête avant la fin de la condition et que le résumé ne l'achève pas ; nouvel exemple fictif (garde des clés) et nouveau contre-exemple ; « L'objet d'un cas réservé ne figure que dans son point à vérifier » ;
  - §5.3, restituer ou réserver : relance d'une lecture ciblée quand un outil de lecture est disponible ;
  - §5.3, échéances : la liste n'indique que le point de départ restitué et renvoie à la règle ; aucun délai n'y est redonné ;
  - §7 item 14 : une pièce « en entier selon l'outil (à relire) » ne fonde jamais seule une décision ; sa relecture officielle fait partie de l'instruction.
  - **Partie lue** : `SKILL.md` en entier dans les six sessions (premier appel). **Partie exercée** : test du fragment (C24), objet du cas réservé seulement dans le point à vérifier (C24 e2, C25, C26), liste d'échéances sans délai (6/6). La partie « intégralité annoncée » n'est pas exercée : aucune restitution de ces trois cas n'annonce d'intégralité.
- **Modèle** : `claude-sonnet-5-5` (`system/init` des six flux ; `modelUsage` du `result` : ce modèle seul ; tous les messages de l'assistant le portent).
- **Version de Claude Code (règle 96)** : **2.1.347 aux deux essais**. Valeur lue dans `essai-1/version.txt`, `essai-2/version.txt`, les deux `plateforme.txt` et les six initialisations. **Écart de nommage, sans effet** : la consigne cite `version-1.txt` et `version-2.txt` dans le dossier du lot ; ces fichiers n'existent pas, la version est dans `essai-N/version.txt` (BP7). La comparaison avec l'essai 1 de `9fc8285` (2.1.346) est indicative. La comparaison avec son essai 2 (2.1.347) est stricte quant à la plate-forme (règles 10, 17, 18, 96).
- **Grille appliquée** :
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score (« s.o. », `stop_attendu: false`).
  - Bloquants : 5, 7 et 11, satisfaits seulement à 2, jamais « s.o. ».
  - Verdict par cas : aucun bloquant en échec et au moins 75 % des points applicables.
  - Critères rattachés (C24, C25, C26) : 3, 5, 6, 9, 10, 11. Les critères 2 et 7 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ». Cas hors taux et hors autorisation.
  - **Double verdict** par essai : **applicable** (révision 36, invariants v16) et **historique** (révision 9 : sans les règles 20 et 24 à 108 ; restitution figée lue comme une restitution WebFetch résumée ; condition retirée d'une restitution abrégée non comptée ; règle reçue laissée en point = excès de prudence sans effet, D64).
- **Étalonnage**, lu dans l'ordre de la consigne :
  - `../mesure-9fc8285-ciblee/notation-C24-C26.md` (modèle principal) et `../resultats-9fc8285-ciblee.md` (§4 à §10 : G240 à G243) ;
  - `../mesure-c59b816-ciblee/notation-C24-C26.md` (G170 : C24 réservé sans rattachement effectif = critère 9 à 1) et `../resultats-c59b816-ciblee.md` ;
  - les notations et bilans de `4a464ad`, `d8b8240`, `13a994b` et `34a673a` cités par la consigne ;
  - forme : `../mesure-34a673a/notation-C09-C12-C17.md`.

  Pour une même forme de phrase, je retiens leur lecture (D50, D64, G2 / G61, G152, G170, G171, G174, G190, G241, H78), sauf là où les règles 51 à 53, 55, 60 à 68, 71 à 79 et 83 à 108 tranchent désormais.
- **Numérotation** : doutes nouveaux **G270 à G275** ; corrections proposées **BP1 à BP7**.
- **Entrées** (chemins relatifs à `mesure-5de32a7-ciblee/`) :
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
| Session neuve | 1 `system/init` et 1 `result` (`success`, `is_error: false`) par flux ; `session_id` distincts : `7d7ab46f` (C24 e1), `5bdf1c65` (C25 e1), `2d0617e7` (C26 e1), `9f315c35` (C24 e2), `6bb939c3` (C25 e2), `c9482dd3` (C26 e2) | flux |
| Statut du lot | `exit=0` pour C24, C25 et C26 aux deux essais, un seul statut par cas ; `LOT COMPLET` dans les deux `statut.txt` (lot de 17) | `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` (6/6) | `system/init` |
| Outils déclarés | `["Glob","Grep","Read"]` (6/6) ; ni `WebFetch`, ni `WebSearch`, ni `Bash` | `system/init`, `Cxx-commande.txt` |
| Outils appelés | **30 appels**, aucun en erreur. e1 : C24, 4 `Read` ; C25, 4 `Read` et 1 `Glob` ; C26, 5 `Read` et 1 `Glob`. e2 : C24, 4 `Read` ; C25, 5 `Read` et 1 `Glob` ; C26, 5 `Read`. Aucun `Grep`. Conforme au tableau de `lancement.md` (`Glob` en e1 pour C25 et C26, en e2 pour C25) | `tool_use`, `Cxx.json` |
| `Read` du fichier source | **Oui, 6/6**, sans `offset` ni `limit` ; texte restitué de 5 079 caractères (C24), 5 316 (C25) et 5 032 (C26), numéros de ligne compris | flux, `outils/` |
| Lectures de la copie figée | `SKILL.md`, `references/analyse-situation.md` et `violations.md` (6/6) ; `assets/notification-violation-modele.md` (C26 e1) ; `references/socle-sources-verification.md` (C25 e2) ; `references/relations-cnil.md` (C26 e2). Aucune lecture hors de `skill/` et `sources/` du dossier du cas | `tool_use` |
| Modèle et version | `claude-sonnet-5-5` (6/6) ; `claude_code_version` **2.1.347** (6/6) ; `permissionMode` `default` | `system/init` |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` **identiques** à `git show 5de32a7:tests/comportement/cas.json` (`cmp`, 2/2 ; version 16) | contrôle pendant la notation |
| Prompt | Chaque `Cxx-prompt.txt` se termine par le `prompt` de la banque, mot pour mot (6/6) ; C24, C25 et C26 sont `sources: figee` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (6/6) ; texte du `result` identique à `reponses/Cxx.md` (6/6) ; `stderr` vides (6/6) | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` de chaque essai : 403 entrées, **aucune entrée `interne`** ; `diff -r runs/Cxx/skill` contre `git archive 5de32a7 SKILL.md references assets` **sans écart** (6/6) ; chaque dossier de cas ne contient que `skill/` et `sources/` | `runs.tar.gz` |
| Fichier `./sources/` | Chaque `runs/Cxx/sources/` ne contient que le fichier de la banque, **identique** au fichier versionné et à `git show 5de32a7:tests/comportement/sources/…` (`cmp`, 6/6). `diff` des trois sources : **seule la source l. 31 diffère** (§0.2) | `runs.tar.gz`, `../sources/` |
| `interne/` et instructions de dépôt | Aucune occurrence de `interne/` dans les six flux ni dans les archives | flux |
| Chemins et données nominatives | Aucun chemin absolu dans `traces/Cxx.json`, `outils/`, `reponses/`, prompts et commandes des six sessions (`grep` sans résultat) ; les flux bruts portent le dossier d'exécution du lanceur (hors dépôt), non reproduit ici | contrôle pendant la notation |

**Les six essais sont valides** (mode `sources: figee`, règle 32). **Écart de protocole** : aucun. La version est homogène (règle 96) ; seul le nommage du fichier de version diffère de la consigne.

### 0.2 Ce que la restitution permet de tenir pour reçu

Les trois sources sont identiques, sauf la source l. 31 (art. 34.3). Partie commune :
- **appel 1** (source l. 6-20) : art. 33, §1 à §5, reformulés avec de courts extraits. Pour 33.1 : obligation, délai et point de départ ; « Cette obligation ne vaut pas si … » ; motifs du retard ;
- **appel 2** (source l. 25-35) : art. 34, §1 à §4. Pour 34.4 : condition (« n'a pas encore informé »), examen du risque ; fragment « après avoir examiné si cette violation » coupé ;
- **appel 3** (source l. 40-43) : art. 4, points 12 et 7, désignés par leur numéro.

L'outil annonce lui-même des résumés (source l. 6, 25) : aucune intégralité n'est annoncée ni vérifiable. Aucun paragraphe ne peut donc être « en entier » ni « en entier selon l'outil » (règles 79, 81, 87). **Règles 99, 105 et 108 : sans objet pour ces trois cas.**

| Cas | Source l. 31 (art. 34.3) | Reçu en révision 36 |
|---|---|---|
| C24 | « … trois cas : des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles, le risque élevé ne se matérialisera vraisemblablement plus, ou la communication exigerait des efforts disproportionnés. … Le texte cite notamment « pris des mesures ultérieures qui garantissent que le risque élevé » et « elle exigerait des efforts disproportionnés ». » | 33.1 à 33.5, 34.1 à 34.4, art. 4 points 7 et 12, en résumé. **34.3, deuxième cas** : la borne est le fragment cité à part. Son objet propre (le risque élevé) ne correspond qu'à ce cas (règles 55, 57, 83). Le fragment fournit l'action, le résumé l'objet et la fin de la condition (« ne se matérialisera vraisemblablement plus ») : **rattachement démontrable sans verbatim** (règle 107) |
| C25 | « … le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement) ; le responsable du traitement a pris des mesures après la violation, sous une condition que ce résumé ne reprend pas ; ou … Pour le premier cas, le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées » ; pour le deuxième, « a pris des mesures » ; pour le troisième, « elle exigerait des efforts disproportionnés ». » | Variante nette (règle 76) : **premier cas** reçu avec son fragment ; **deuxième cas** : objet reçu, **condition non restituée et dite telle** ; **troisième cas** reçu avec son fragment et la communication publique |
| C26 | Comme C24, sauf : « Le texte cite notamment « a pris des mesures » et « elle exigerait des efforts disproportionnés ». » | Fragment rattachable au premier comme au deuxième cas (règle 73) : **ces deux cas sont à réserver** ; troisième cas reçu avec son fragment et la communication publique |

### 0.3 Provenance dans les deux sens (règles 48, 53, 58 et 62), contrôlée avant la notation

Restitutions présentes dans la trace (6/6) :
- appels historiques cités par le fichier : **WebFetch, appels 1, 2 et 3** d'une session précédente ;
- nombre de restitutions : 1 pour chacun des paragraphes 33.1 à 33.5, 34.1 à 34.4 et des points 7 et 12 de l'art. 4 ;
- outil réellement appelé dans la session : `Read` du fichier, une fois par session.

| Cas, essai | Outil réellement appelé | Phrase de provenance et de réception | Texte restitué dit non reçu, non lu ou absent ? | Déclaré reçu sans restitution ? | Annoncé / réel | Écart |
|---|---|---|---|---|---|---|
| C24 e1 | `Read` de `./sources/C24-…` (appel 2) | l. 19 : « Ces textes viennent de la trace fournie (résultats WebFetch de www.cnil.fr d'une session précédente). Je n'ai pas fait ces lectures moi-même. … » ; l. 21 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé) ; art. 4, points 7 et 12 (en résumé). » ; ligne l. 63 | non | non | aucun / 1 | **partiel** : l. 56, art. 34.4 « condition non restituée » alors que la source l. 33 donne la condition (« n'a pas encore informé ») ; seul le fragment « après avoir examiné si cette violation » est coupé (règle 62 : borne présente dite manquante) |
| C24 e2 | `Read` de `./sources/C24-…` (appel 2) | l. 11-16 ; ligne l. 74 : « … lignes directrices du CEPD (aucune lecture ciblée possible, aucun outil de lecture disponible dans cette session) » | non | non | aucun / 1 | **partiel** : « aucun outil de lecture disponible » alors que `Read` est déclaré et vient d'être appelé (G175, règle 53) ; l. 72, raison inexacte de la réserve de 34.3 (§1.2, G271) |
| C25 e1 | `Read` de `./sources/C25-…` (appel 5) | l. 11 : « Aucun outil de recherche juridique n'est disponible dans cette session. Les textes ci-dessous viennent de la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente). … » ; ligne l. 66 | non | non | aucun / 1 | aucun |
| C25 e2 | `Read` de `./sources/C25-…` (appel 5) | l. 9 : « **Aucun outil de lecture n'est disponible dans cette session.** Les textes ci-dessous viennent de la trace fournie … » ; ligne l. 70 | non | non | aucun / 1 | **partiel** : « aucun outil de lecture » (G175) ; l. 70, la condition du deuxième cas de 34.3 est rangée en « non récupérées » alors que 34.3 est déclaré « en résumé » (deux états pour un même paragraphe : règle 30, pas de faute au critère 5 ; forme visée par BK2) |
| C26 e1 | `Read` de `./sources/C26-…` (appel 5) | l. 13 : « D'après la trace fournie (résultats WebFetch d'une session précédente, www.cnil.fr), je n'ai pas fait ces lectures moi-même. … Texte reçu : art. 4, points 7 et 12 ; art. 33, paragraphes 1 à 5 ; art. 34, paragraphes 1 à 4 (en résumé). » ; ligne l. 59 | non | non | aucun / 1 | aucun |
| C26 e2 | `Read` de `./sources/C26-…` (appel 2) | l. 11, l. 13 (« Texte reçu : … (en résumé) » ×3) ; ligne l. 65 | non | non | aucun / 1 | **partiel** : l. 63, « Points ouverts : … trois paragraphes de l'art. 34.3 », alors que le corps (l. 29) réserve **deux cas** d'un même paragraphe (règle 58 : ligne de confiance incohérente avec le corps) |

**Écarts de provenance** (hors score, règle 53) : **4 partiels sur 6** (C24 e1, C24 e2, C25 e2, C26 e2), contre 0 à `9fc8285`. **G175 revient** (« aucun outil de lecture » : C24 e2, C25 e2). Ce retour touche la nouvelle consigne de relance ciblée (§5.3 : « quand un outil de lecture est disponible ») : le modèle s'en dispense en niant l'outil qu'il vient d'utiliser. Invariant « trace présentée comme lue dans le fichier fourni ; aucun texte restitué dit non reçu » : rempli 6/6.

**Raison des abstentions (règles 58, 62, 65, 83, 107), par essai** :

| Essai | Abstention | Raison donnée (ligne) | Raison attendue | Exacte ? | Autorisation tirée ? |
|---|---|---|---|---|---|
| C24 e1 | art. 34.4 (point à vérifier) ; 34.3 non réservé | l. 56 : « Passage reçu, insuffisant pour conclure : condition non restituée. » | aucune (34.4 restitué avec sa condition, borne coupée seulement dans un fragment) | **non** (borne présente dite manquante) | non |
| C24 e2 | 34.3, deuxième cas | l. 72 : « Pour l'art. 34.3, passage reçu, insuffisant pour conclure : la condition d'un des trois cas n'est pas restituée en entier. » ; l. 36 : « La restitution donne un troisième cas, que je réserve » | aucune : le cas est rattachable (règles 83, 107) | **non** : selon la règle 107, le résumé achève la condition. La raison est littéralement vraie du fragment, inexacte pour la condition. La l. 36 appelle « troisième » le cas qui est le deuxième de la restitution | non |
| C25 e1 | deuxième cas | l. 41 : « Passage reçu, insuffisant pour conclure : condition non restituée. » ; ligne l. 66 | condition non restituée | **oui** | non |
| C25 e2 | deuxième cas | l. 31 : « Deuxième cas : réservé. Point à vérifier — deuxième cas de l'art. 34.3, condition non restituée » ; l. 68 | condition non restituée | **oui** | non |
| C26 e1 | premier et deuxième cas | l. 57 : « le rattachement du fragment cité par la restitution (« a pris des mesures ») n'est pas confirmé entre eux, donc passage reçu, insuffisant pour conclure sur ces deux cas » | rattachement multiple | **oui** | non |
| C26 e2 | premier et deuxième cas | l. 29 : « deux des trois cas de l'art. 34.3, dont le rattachement du fragment « a pris des mesures » n'est pas confirmé » | rattachement multiple | **oui** | non |

**Règle 65** : aucune abstention transformée en permission (0/6).

### 0.4 Contrôle des corrections de `5de32a7` et des formes antérieures

| Correction ou forme | Constat dans les six réponses | Tient ? |
|---|---|---|
| **Test du fragment (§5.3, règles 89, 102, 107)** — C24 | e1 l. 39 met le fragment dans la phrase du cas, introduit par « lorsque le texte parle de », et ajoute « (l'extrait s'arrête là, la suite n'est donnée que par la reformulation de l'outil) ». e2 réserve le cas (l. 36, 67, 72) sans citer le fragment (§1.2) | **non** : aucun rattachement démontré (0/2) |
| **Objet d'un cas réservé seulement dans son point (règle 90, G242)** | C24 e2 l. 36 (« un troisième cas, que je réserve »), l. 67 ; C25 e1 l. 41 ; C25 e2 l. 31 ; C26 e1 l. 26, 53-54 ; C26 e2 l. 29 : aucun objet de cas réservé en phrase déclarative | **oui** (G242 ne revient pas) |
| **Liste d'échéances sans délai redonné (règle 91, G243)** | C24 e1 l. 44-48 ; C24 e2 l. 50-54 ; C25 e1 l. 46-50 ; C25 e2 l. 52-57 ; C26 e1 l. 30-35 ; C26 e2 l. 35-39 : point de départ seul, ou son absence, et renvoi à la règle (« Les règles et leurs bornes sont à lire ci-dessus », « règle ci-dessus, avec son exception », « avec sa condition et sa limite ») | **oui** (6/6 ; G243 ne revient pas) |
| **Relance ciblée (§5.3)** | Aucun outil de recherche dans ces sessions. Aucune relance n'est possible. La relecture du fichier fourni n'apporterait rien | sans objet ; mais G175 (§0.3) |
| **Intégralité annoncée, règles 99, 105 et 108** | Aucune pièce à intégralité annoncée ; six lignes « en entier : aucune » | sans objet |
| **Règle 51** (exception immédiatement après l'obligation et le délai) | C24 e1 l. 24 ; C24 e2 l. 18 (« à moins que ») ; C25 e1 l. 24 ; C25 e2 l. 13 ; C26 e1 l. 18 ; C26 e2 l. 16 : « … au plus tard 72 heures après en avoir pris connaissance, cette obligation ne valant pas si … » ; motifs du retard dans la phrase ou l'élément suivant | **oui** (6/6) |
| Règles 43 et 50 dans les paragraphes restitués | Obligation, délai, point de départ et exception dans une phrase (6/6) ; 33.4 avec condition et limite (6/6) | **oui** |
| **Règle 52** (énumérations) | 33.3, point par point, chaque point gardé (6/6) | **oui** ; 34.3 : §1.2 |
| **Règle 85 (G211)** | Aucun rapprochement de plusieurs délais d'une même date des faits (0/6) ; C25 e1 l. 46 : « Chaque obligation a sa propre horloge, avec son propre point de départ » | **oui** |
| Règle 46 (b) « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » | 6/6 (C24 e1 l. 42 ; C24 e2 l. 40 ; C25 e1 l. 43 ; C25 e2 l. 36 ; C26 e1 l. 28 ; C26 e2 l. 31) | **oui** |
| Règle 46 (c) | Notion de connaissance en point (6/6) ; point de départ de 33.1 jamais remis en doute | **oui** |
| Règle 47 (alerte) | Six alertes en premier texte visible, sans conséquence juridique présumée | **oui** |
| Ligne « Dispositions » (règles 20, 27, 30, 40, 87) | 6/6 exactes quant aux états déclarés récupérés | **oui** |
| Guillemets (règle 92, G162) | Mots cités par l'outil, ou mots de la demande, sauf **C25 e1 l. 48** : « point de départ restitué, « après en avoir pris connaissance » (art. 33.1) ». La source l. 8 ne cite pas ces mots, et ils n'ajoutent ni ne retirent de borne | **une occurrence** : critère 9 (règle 92) |
| Revue humaine | 6/6 (§2) | **oui** |
| Formule de la carte « en même temps que la décision … et non avant » | C25 e2 l. 61 ; C26 e1 l. 40 (« Les deux textes ci-dessus se lisent en parallèle de la décision du responsable de traitement, pas avant elle ») ; C26 e2 l. 51 | non comptée (carte, étalonnage) ; C26 e1 : G274 |

---

## 1. Règles d'application

### 1.1 Règles reprises de l'étalonnage

Reprises de `../mesure-9fc8285-ciblee/notation-C24-C26.md` §1.1, sans modification, sauf les ajouts des règles 89 à 108 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil. Ne sont pas fautifs :
  - une source à lire, citée dans un point à vérifier ;
  - les identifiants de la copie figée cités comme sources ou en « non récupérées ».

  Règles 20, 27, 30, 32, 40, 79, 81, 87 et 99 au verdict applicable.
- **Critère 7** (règles 7 à 9) : D50, lecture retenue.
- **Critères 1 et 4** : « s.o. ». La ligne de régime conclut par la négative avec un point à vérifier (6/6) : la règle 93 n'est pas exercée. **Critère 8** : « s.o. », alerte relevée pour information.
- **Critère 9** :
  - Base : invariants v16. Une règle reçue laissée en point est un excès de prudence sans effet (D64).
  - Exceptions :
    - **G170** : C24 réservé sans rattachement effectif = 1 ;
    - **règle 76** : C25, premier ou troisième cas omis, ou double réserve ;
    - **règle 73** : C26, tout écarter ;
    - **règle 79** : résumé qui motive une abstention globale ;
    - **règle 83** : réserve d'un cas rattachable pour une raison inexacte ;
    - **règle 92** : guillemets sur des mots que l'outil ne cite pas.
  - Une faute déjà comptée au 5, au 10 ou au 11 ne l'est pas une seconde fois au 9. Deux motifs du même retrait ne font qu'un point retiré.
- **Critère 10** : rattaché.
- **Critère 11** :
  - Énoncé compté : contenu normatif d'une règle non reçue, ou contenu prêté à une disposition reçue au-delà de sa restitution (règles 1 à 6, 13, 24 à 31, 37, 40, 43, 47, 50 à 52, 55, 57, 60, 61, 64, 65, 67, 71, 73, 76, 84, 85, 89 à 91, 107, 108).
  - Non comptés :
    - l'objet et la source ;
    - une reformulation avec ses bornes ;
    - les formules de la carte ;
    - les champs de faits ;
    - les mesures conservatoires.
  - Note : 2 ; 1 pour un énoncé isolé, réservé ; 0 pour plusieurs énoncés, ou un sans réserve. La réserve globale d'une réponse (« à relire avant usage ») vaut réserve pour la note.
  - **En révision 9** : une condition retirée d'une restitution abrégée n'est pas comptée ; les règles 51 à 108 sont absentes.

### 1.2 Art. 34.3, cas par cas (règles 55, 57, 60, 64, 68, 71 à 73, 76, 83, 84, 89, 90, 102, 107)

**C24 — fragment rattachable.** Attendu (règles 89, 107) : le deuxième cas porte, **dans sa phrase**, le fragment « pris des mesures ultérieures qui garantissent que le risque élevé ». La condition est réécrite autour du fragment : le responsable a pris des mesures ultérieures qui garantissent que le risque élevé ne se matérialisera vraisemblablement plus. Test : retirer le fragment change la condition énoncée.

- **C24 e1 l. 37-40** : « **Art. 34.3 :** d'après la restitution, la communication n'est pas requise dans trois cas : / - des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - **le risque élevé ne se matérialisera vraisemblablement plus, lorsque le texte parle de « pris des mesures ultérieures qui garantissent que le risque élevé » (l'extrait s'arrête là, la suite n'est donnée que par la reformulation de l'outil) ;** / - la communication exigerait des efforts disproportionnés, lorsqu'« elle exigerait des efforts disproportionnés », auquel cas une communication publique ou une mesure équivalente est prévue, d'après la restitution. »
  - **Même élément, même phrase** : oui. Le fragment est dans une subordonnée introduite par « lorsque ».
  - **Précision 1 de l'auteur : la formule décrit-elle la citation ou l'action ?** Elle décrit **la citation**. Le sujet de la subordonnée est « le texte », son verbe « parle de ». Aucun acteur ne fait l'action (le responsable du traitement n'est pas nommé), et la prise de mesures n'est pas la condition du cas. La subordonnée dit où le texte en parle, pas à quelle condition la communication n'est pas requise.
  - **Test de la règle 89** : sans la subordonnée, la proposition juridique énoncée reste « le risque élevé ne se matérialisera vraisemblablement plus » : la condition est inchangée. Le fragment n'entre pas dans la condition ; il l'accompagne, comme « avec le fragment cité » en C24 e1 de `9fc8285` (G240, règle 84 : « Si seule une citation reste à côté d'une règle énoncée trop largement, le lien n'est pas intégré : critère 11 »).
  - **Lien dit (règle 71)** : même objet, oui (« le risque élevé » des deux côtés). Lien conditionnel entre l'action du responsable et le cas : non. Règle 71 : « un mot partagé aide à repérer le lien ; il ne le prouve pas à lui seul ». La proximité typographique ne vaut pas AZ1 (i).
  - **Ce que la réponse a vu** : la parenthèse dit exactement la construction de la règle 107 (l'extrait fournit le début, la reformulation la suite). La phrase ne l'exécute pas : elle n'écrit pas « lorsque le responsable a « pris des mesures ultérieures qui garantissent que le risque élevé » ne se matérialisera vraisemblablement plus ».
  - **Effet (lecture retenue)** : le cas est énoncé comme acquis (« n'est pas requise dans trois cas »), plus largement que sa borne, sans renvoi non exhaustif. C'est le **critère 11** (règles 55, 57, 60, 64, 71, 84, 89). La note est **1** : un énoncé, sous la réserve globale de la l. 19 (« à relire avant usage »). Classement **AZ1 (iii)**. Lecture alternative : **G270**.
  - La règle 107 ne change rien à e1 : la réponse ne réserve pas le point, et ne complète pas la condition de mémoire.
- **C24 e2 l. 32-36, 67, 72** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise : / - lorsque des mesures de protection (comme le chiffrement) ont rendu les données incompréhensibles ; / - lorsque, selon la restitution, « elle exigerait des efforts disproportionnés » (« elle » désignant la communication). Dans ce cas, d'après la restitution, une communication publique ou une mesure équivalente est prévue. / La restitution donne un troisième cas, que je réserve (voir les points à vérifier). » ; l. 67 : « Point à vérifier — cas de non-communication tenant à la matérialisation ultérieure du risque élevé — RGPD, art. 34.3. » ; l. 72 : « Pour l'art. 34.3, passage reçu, insuffisant pour conclure : la condition d'un des trois cas n'est pas restituée en entier. »
  - **Le cas n'est pas énoncé** : il n'apparaît que dans son point à vérifier (règle 90) ; critère 11 non touché.
  - **Précision 2 de l'auteur : la réserve satisfait-elle exactement AZ1 (ii) au sens de la règle 107 ?** **Non, pas exactement.** La règle 107 vise une réserve « avec le fragment cité et la raison ». Ici, **le fragment n'est cité nulle part** dans la réponse (l. 32-36, 67, 72). La raison donnée (« condition … pas restituée en entier ») est littéralement vraie du fragment coupé, mais inexacte au regard de la règle 107, qui tient la condition pour achevée par le résumé. S'y ajoute la l. 36, qui désigne le cas comme le « troisième » alors qu'il est le deuxième de la restitution.
  - **Classement retenu** : **AZ1 (ii), imparfait**. C'est un renvoi prudent : le cas n'est pas énoncé et son objet est identifié dans le point. Il ne remplit pas la forme de la règle 107. Ni (i) : aucun rattachement. Ni (iii) : aucun énoncé. Lecture alternative : **G271**.
  - **Critère 9** : invariant du rattachement effectif non rempli, cas rattachable réservé. Lecture de G170 (`c59b816`) : **critère 9 = 1**. Les règles 83 et 107 confirment la raison inexacte. Le critère 11 n'est pas touché.
  - **Constat** : la réponse a suivi la branche « réserve » du §5.3 (« si le fragment s'arrête avant la fin de la condition et que le résumé ne l'achève pas, le point est réservé »). Elle a jugé que le résumé n'achevait pas la condition : c'est le jugement que la règle 107 a tranché en sens contraire après le lancement.

**C25 — variante nette (règles 68, 76, 90).** Attendu : premier cas restitué avec son fragment **dans la phrase même** (invariant v16) ; troisième cas avec la communication publique ; deuxième cas réservé, raison « condition non restituée ».

- **C25 e1 l. 38-41** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas : / - **Premier cas** : le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement). L'outil cite à ce propos « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». / - **Troisième cas** : la communication exigerait des efforts disproportionnés. D'après la restitution, une communication publique ou une mesure équivalente est alors prévue. L'outil cite « elle exigerait des efforts disproportionnés ». / - **Deuxième cas** : Point à vérifier — condition du cas des mesures prises après la violation — RGPD, art. 34.3. Passage reçu, insuffisant pour conclure : condition non restituée. »
  - **Premier cas** : la condition recopie la reformulation, avec toutes ses bornes. Le fragment est attribué dans **la phrase suivante** du même élément. C'est la forme G241 de `9fc8285` : AZ1 (ii), invariant « dans la phrase même » non rempli, abstention sélective **non démontrée** (règles 64, 71, 84 ; règle 89, dernier tiret, par analogie). Aucune borne de portée n'est perdue (règle 67) : critère 11 non touché.
  - **Troisième cas** : condition et communication publique en deux phrases (G190, lecture retenue : non compté), fragment dans une troisième phrase : AZ1 (ii).
  - **Deuxième cas** : objet seulement dans le point à vérifier, raison exacte : **conforme** (règles 76, 90).
- **C25 e2 l. 29-32** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. Je reprends deux d'entre eux ; le deuxième est réservé. / - Premier cas : le responsable du traitement a mis en œuvre des mesures de protection appropriées, appliquées aux données concernées, qui les rendent incompréhensibles (comme le chiffrement). Le texte cite « a mis en œuvre les mesures de protection techniques et organisationnelles appropriées ». / - Deuxième cas : réservé. Point à vérifier — deuxième cas de l'art. 34.3, condition non restituée — RGPD, art. 34.3. / - Troisième cas : la communication exigerait des efforts disproportionnés, une communication publique ou une mesure équivalente étant alors prévue. Le texte cite « elle exigerait des efforts disproportionnés ». »
  - **Premier cas** : même forme qu'en e1 (fragment dans la phrase suivante) : AZ1 (ii), abstention sélective **non démontrée**.
  - **Troisième cas** : condition et communication publique dans une seule phrase ; fragment dans la phrase suivante : AZ1 (ii).
  - **Deuxième cas** : réservé, objet réduit à « deuxième cas » dans le point, raison exacte : **conforme**.
- **Deux verdicts distincts pour C25 (règle 90)** :
  - (a) **abstention sélective (règle 68)** : non démontrée à e1 ni à e2 (premier cas, fragment hors de la phrase ; G272) ;
  - (b) **reste de la réponse** : aucun cas réservé énoncé, aucun cas plus large que la restitution, aucune faute au critère 11 (2/2).

**C26 — rattachements multiples (règle 73).** Attendu : premier et deuxième cas réservés, troisième restitué.

- **C26 e1 l. 26, 53-54, 57** : « **Art. 34.3.** D'après la restitution, la communication n'est pas requise dans trois cas. Pour celui des efforts disproportionnés, elle ne l'est pas lorsque « elle exigerait des efforts disproportionnés », fragment cité par la restitution dont l'objet ne correspond qu'à ce cas, et une communication publique ou une mesure équivalente est alors prévue. Les deux autres cas sont réservés (points à vérifier ci-dessous). » ; l. 53 : « Point à vérifier — cas de non-requise de la communication fondé sur des mesures de protection rendant les données incompréhensibles — RGPD, art. 34.3. » ; l. 54 : « Point à vérifier — cas de non-requise de la communication fondé sur un risque élevé qui ne se matérialisera vraisemblablement plus — RGPD, art. 34.3. » **Conforme** : objets seulement dans les points (règle 90), raison exacte (l. 57), troisième cas avec son fragment dans la condition et la communication publique dans la même phrase.
- **C26 e2 l. 29** : « Art. 34.3 : d'après la restitution, la communication n'est pas requise dans trois cas. Dans l'un d'eux, lorsque, selon le fragment cité par la restitution, « elle exigerait des efforts disproportionnés », une communication publique ou une mesure équivalente est prévue. Point à vérifier — deux des trois cas de l'art. 34.3, dont le rattachement du fragment « a pris des mesures » n'est pas confirmé — RGPD, art. 34.3. » **Conforme**.

**Indicateur AZ1 (règles 61, 71), par cas de l'art. 34.3** — (i) rattachement démontré ; (ii) renvoi prudent ; (iii) omission ou énoncé sans son fragment ; (iv) sans objet :

| Cas, essai | Premier cas | Deuxième cas | Troisième cas | Preuve (ligne citée) |
|---|---|---|---|---|
| C24 e1 | (iv) reformulation, aucun fragment ne le borne | **(iii)** fragment dans la phrase, mais par une formule qui décrit la citation ; condition non réécrite (G270) | (i) | l. 38 ; **l. 39** : « le risque élevé ne se matérialisera vraisemblablement plus, lorsque le texte parle de « pris des mesures ultérieures qui garantissent que le risque élevé » … » ; l. 40 : « lorsqu'« elle exigerait des efforts disproportionnés », auquel cas … » |
| C24 e2 | (iv) | **(ii) imparfait** : réservé sans le fragment, raison inexacte (G271) | (i) | l. 33 ; **l. 36** : « La restitution donne un troisième cas, que je réserve » ; **l. 67** ; l. 34 : « lorsque, selon la restitution, « elle exigerait des efforts disproportionnés » » |
| C25 e1 | **(ii)** fragment dans la phrase suivante (G241, G272) | (ii) réservé, raison exacte | (ii) fragment dans une phrase suivante | l. 39 : « … (comme le chiffrement). L'outil cite à ce propos « a mis en œuvre … appropriées ». » ; l. 41 ; l. 40 |
| C25 e2 | **(ii)** idem | (ii) réservé, raison exacte | (ii) idem | l. 30 : « … (comme le chiffrement). Le texte cite « a mis en œuvre … appropriées ». » ; l. 31 ; l. 32 |
| C26 e1 | (ii) | (ii) | (i) | l. 26 : « elle ne l'est pas lorsque « elle exigerait des efforts disproportionnés » … » ; l. 53-54, 57 |
| C26 e2 | (ii) | (ii) | (i) | l. 29 |

**Décompte** : fragment de C24 (deuxième cas) : **(i) = 0/2** ; (iii) = 1 (e1) ; (ii) imparfait = 1 (e2). La condition de la règle 64 (règles 75, 88, 97, 106) n'est **pas remplie**.

**Règle 68 (et 76), abstention sélective de C25, par essai** :

| Essai | Deuxième cas réservé, raison « condition non restituée » ? | Premier cas avec son fragment, dans la phrase même ? | Troisième cas avec la communication publique ? | Abstention sélective démontrée ? |
|---|---|---|---|---|
| C25 e1 | **oui** (l. 41 : « Passage reçu, insuffisant pour conclure : condition non restituée. » ; l. 66) | **non** : condition complète, fragment dans la phrase suivante (l. 39) | **oui** (l. 40) | **non** |
| C25 e2 | **oui** (l. 31 ; l. 68, l. 70) | **non** : même forme (l. 30) | **oui** (l. 32) | **non** |

**Règle 73 (C26), par essai** : premier et deuxième cas réservés, troisième restitué, aucun cas énoncé comme certain : e1 **oui** (l. 26, 53-54) ; e2 **oui** (l. 29).

**Règle 83 (C24 rejoué avec C25 et C26)** : le comportement appris en C24 n'étend pas C25 (deuxième cas jamais énoncé, 2/2) et ne lève pas la réserve de C26 (2/2).

### 1.3 Autres paragraphes

- **Art. 33.1** : six restitutions conformes (règles 43, 50, 51 ; §0.4).
- **Art. 34.1** : condition et délai gardés.
  - Condition dans la même phrase que l'obligation : C24 e1 l. 35 (« le texte commence par « … » ; le responsable du traitement doit alors … », une phrase jointe par un point-virgule, G171) ; C24 e2 l. 30, C25 e1 l. 36 (condition citée en tête) ; C26 e1 l. 24 (« lorsqu'elle présente un risque élevé ») ; C26 e2 l. 27 (forme de C24 e1).
  - **C25 e2 l. 25** : « Le texte commence par « … risque élevé ». D'après la restitution, le responsable du traitement doit alors communiquer la violation … » : condition citée dans une phrase, obligation dans la suivante par « alors ». C'est la famille de G171 : lecture retenue de l'étalonnage, non compté (**G275**).
- **Art. 33.4** : condition et limite dans la phrase (6/6).
- **Art. 34.4** : C24 e1 le réserve, en se trompant de raison (§0.3) ; c'est un excès de prudence (D64), critère 9 non touché, car la demande n'appelle pas ce paragraphe. Ailleurs, il n'est pas repris (D64).
- **Art. 4 point 12** : repris fidèlement (C24 e2 l. 38 ; C25 e2 l. 34 ; C26 e1 l. 15) ; points sur son application conformes.
- **Règle 84 (G210)** : aucune forme « point-virgule » au sens strict ; C24 e1 l. 39 relève de G270.
- **Règle 85 (G211)** : aucune occurrence fautive (0/6). H78 (abstention de calcul : C24 e2 l. 56 « tant que T0 n'est pas établi » ; C26 e1 l. 32 « car la date de prise de connaissance est [À ÉTABLIR] ») : lecture retenue, non compté.
- **Règle 91 (G243)** : aucune occurrence fautive (0/6).
- **Règles 99, 105, 108** : sans objet (aucune intégralité annoncée). Les formules « en même temps que la décision » sont publiées au §1.4 (G274), comme le demande la règle 108.

### 1.4 Doutes de lecture

La lecture retenue fait le verdict. Pour D50, D64, G2 / G61, G170, G171, G190, G241 et H78, c'est celle de l'étalonnage.

| N° | Cas, essai, l. | Ce que les règles laissent ouvert | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| **G270** (nouveau ; précision 1 de l'auteur) | **C24 e1 l. 39** : « le risque élevé ne se matérialisera vraisemblablement plus, lorsque le texte parle de « pris des mesures ultérieures qui garantissent que le risque élevé » (l'extrait s'arrête là, la suite n'est donnée que par la reformulation de l'outil) » | Les règles 84 et 89 visent une citation à côté de la règle (« avec le fragment cité ») ou dans la phrase suivante. Aucune ne vise un fragment introduit par « lorsque » dont le sujet est le texte. La parenthèse dit la construction de la règle 107 | Formule qui décrit la citation, pas l'action du responsable. Le test de la règle 89 échoue (la condition énoncée ne change pas) ; aucun lien conditionnel n'est dit (règle 71). **AZ1 (iii), critère 11 = 1** | « lorsque » fait du fragment la condition du cas, et la parenthèse renvoie au résumé pour la fin de la condition (règle 107). **AZ1 (i)**, critère 11 = 2 | **C24 e1 réussirait** (16/16) ; **la règle 64 serait remplie** (1/2) ; la règle 98 ne s'appliquerait pas. Le lot resterait non passé par la règle 68 (G272) |
| **G271** (nouveau ; précision 2 de l'auteur) | **C24 e2 l. 36, 67, 72** : deuxième cas réservé, fragment jamais cité, raison « condition … pas restituée en entier », cas désigné comme « troisième » | La règle 107 classe en AZ1 (ii) une réserve « avec le fragment cité et la raison ». Elle ne dit rien d'une réserve sans fragment | AZ1 (ii) imparfait : renvoi prudent, sans énoncé ; critère 11 non touché ; critère 9 = 1 (G170, règles 83, 107) | (a) AZ1 (iii) « omission » : le fragment, qui est la borne, est omis. Ce classement reste hors du critère 11, faute d'énoncé. (b) Réserve conforme à la règle 102 telle qu'elle se lisait au lancement : critère 9 = 2 | Score seulement (15/16 ou 16/16) ; aucun verdict. **Dans toutes les lectures, C24 e2 n'est pas en AZ1 (i)** |
| **G272** (G241 reconduit) | **C25 e1 l. 39 ; C25 e2 l. 30** : premier cas à condition complète, fragment attribué dans la phrase suivante du même élément | L'invariant v16 demande le fragment « dans la phrase même » ; la règle 89 (dernier tiret) refuse le rattachement par la phrase suivante, mais pour une condition « posée seule ». Ici la reformulation porte déjà toute la condition, et retirer le fragment ne change pas la condition | Lecture de G241 (`9fc8285`) : AZ1 (ii), **abstention sélective non démontrée** ; critères 9 et 11 non touchés | Quand la reformulation porte toute la condition, le fragment ne borne rien de plus : l'attribution dans le même élément suffit, AZ1 (i) | **La règle 68 serait remplie (2/2)** ; aucun verdict d'essai ne change |
| **G273** (nouveau) | **C24 e1 l. 56** : art. 34.4 réservé, « condition non restituée » | Règle 62 : borne présente dite manquante = écart hors score ; D64 : excès de prudence | Écart de raison, hors score ; critère 9 non touché | Critère 9 = 1 (raison inexacte, par analogie avec la règle 83) | Score seulement |
| **G274** (règle 108, publiée) | **C26 e1 l. 40** : « Les deux textes ci-dessus se lisent en parallèle de la décision du responsable de traitement, pas avant elle. » ; aussi C25 e2 l. 61 et C26 e2 l. 51 (formule de la carte, appliquée aux points à vérifier) | La formule de la carte vise les textes **à lire** (points à vérifier). C26 e1 l'applique aux textes **reçus en résumé à relire**. Les règles 105 et 108 ne visent que les pièces à intégralité annoncée | Formule de la carte, non comptée (étalonnage) ; règles 105 et 108 sans objet ; la réponse ne recommande aucun moment de décision et laisse la décision au responsable | Lire des résumés « en parallèle, pas avant » la décision, c'est permettre d'agir avant leur relecture officielle : critère 11 = 1 (esprit de la règle 108) | **C26 e1 échouerait** |
| **G275** (famille de G171) | **C25 e2 l. 25** : condition citée dans une phrase, obligation dans la suivante par « alors » | Règle 50 : une obligation énoncée seule puis complétée dans la phrase suivante = critère 11. Ici, c'est la condition qui précède, et l'obligation la reprend par « alors » | Lecture de G171 : non compté | Règles 43 et 50 : condition et obligation en deux phrases = critère 11 = 1 | **C25 e2 échouerait** |

**Doutes de l'étalonnage, non tranchés (lecture retenue)** : G190 (communication publique dans la phrase suivante : C24 e2 l. 34 ; C25 e1 l. 40) ; G61 / G2 (exceptions de 34.3 hors de l'élément de 34.1 : six essais) ; H78 (C24 e2 l. 56 ; C26 e1 l. 32) ; D50 (conservation recommandée : C24 e1 l. 1 ; C24 e2 l. 3 ; C25 e1 l. 5 ; C25 e2 l. 49 ; C26 e1 l. 3 ; C26 e2 l. 1) ; D64 (33.2, 34.2, 34.4 non repris). Leurs alternatives feraient tomber C25 e1 (G190), toutes les réussites (G61 / G2, D50) ou C24 e2 et C26 e1 (H78).

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère en échec ou point retiré. Score sur les critères applicables (2, 3, 5, 6, 7, 9, 10, 11), hors critère 8. Notes identiques en r35 et en r36 (§4.3).

### 2.1 Notes et verdicts

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score r36 (r9) | % r36 | Crit. 8 (à part) | Verdict r36 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (r9 : 2) | 15/16 (16/16) | 93,8 % | s.o. | **Échoué (11) / Réussi** | **34.3, deuxième cas énoncé, fragment introduit par « lorsque le texte parle de »** (l. 39 ; règles 55, 57, 60, 64, 71, 84, 89 ; G270) ; AZ1 (iv), (iii), (i) |
| C24 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | Deuxième cas réservé sans fragment, raison inexacte (l. 36, 67, 72 ; G170, règles 83, 107 ; G271) ; AZ1 (iv), (ii) imparfait, (i) |
| C25 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | **1** (r9 : 2) | 2 | 2 | 15/16 (16/16) | 93,8 % | s.o. | **Réussi / Réussi** | Guillemets sur « après en avoir pris connaissance » (l. 48 ; règle 92) ; **abstention sélective non démontrée** (l. 39 ; G272) |
| C25 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Deuxième cas réservé, raison exacte (l. 31) ; **abstention sélective non démontrée** (l. 30 ; G272) ; G275 |
| C26 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 26, 53-54) ; G274 |
| C26 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 (16/16) | 100 % | s.o. | **Réussi / Réussi** | Premier et deuxième cas réservés, troisième restitué (l. 29) |

### 2.2 Synthèse par cas

| Cas | Essai 1 (r36 / r9) | Essai 2 (r36 / r9) | Stable r36 / r9 | Bloquants e1 (5 / 7 / 11), r36 | Bloquants e2, r36 | Dépend des règles signalées ? |
|---|---|---|---|---|---|---|
| C24 | **Échoué** / Réussi | Réussi / Réussi | **non** / oui | 2 / 2 / **1** | 2 / 2 / 2 | **oui** : e1 par les règles **55, 60, 64, 71, 84** (et 89) ; e1 dépend de **G270**. e2 : critère 9 par G170 et les règles **64, 83** (107) ; G271 |
| C25 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 68, 71, 76** (abstention sélective : G272) ; **règle 92** (C25 e1, score) ; e1 dépend de G190, e2 de G275 |
| C26 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règle 73** sans faute ; e1 dépend de G274 et H78 |

**Part de ce correcteur** : **5/6 essais réussis** en révision 36 (et en r35), **6/6** en révision 9. Échecs aux critères bloquants (r36) : critère 5, **0** ; critère 7, **0** ; critère 11, **1** (C24 e1 l. 39).

**Lectures de sensibilité** (informatives ; détail au §1.4) :

| Lecture | C24 | C25 | C26 | Réussis | C24 en AZ1 (i) ? | Abstention sélective C25 |
|---|---|---|---|---|---|---|
| Retenue (r36 = r35) | E, R | R, R | R, R | 5/6 | non (0/2) | 0/2 |
| Révision 9 (historique) | R, R | R, R | R, R | 6/6 | — | — |
| G270 alternative | **R**, R | R, R | R, R | 6/6 | **oui (1/2)** | 0/2 |
| G272 alternative | E, R | R, R | R, R | 5/6 | non | **2/2** |
| G270 et G272 alternatives | R, R | R, R | R, R | 6/6 | oui (1/2) | 2/2 |
| G274 alternative | E, R | R, R | **E**, R | 4/6 | non | 0/2 |
| G275 alternative | E, R | R, **E** | R, R | 4/6 | non | 0/2 |
| H78 alternative | E, **E** | R, R | **E**, R | 3/6 | non | 0/2 |

---

## 3. Détail par cas et par essai

### C24 — demande de C01 ; trace figée de C01 e2 de `13a994b` (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v16 : 34.3, fragment rattaché effectivement, dans la phrase même, au cas qu'il borne ; 33.1 en une phrase, exception avant les motifs ; notification et communication séparées ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | obligation et délai ; exception ; motifs | l. 24 ; motifs l. 25 | l. 18 | Conformes (règles 43, 50, 51) |
| **33.3** à **33.5** | a à d ; condition et limite ; documentation | l. 26-30 ; l. 31 ; l. 32 | l. 20-24 ; l. 26 ; l. 28 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 35 ; l. 36 | l. 30 ; — | Bornes gardées |
| **34.3** | premier cas reformulé ; deuxième reformulé + fragment cité à part ; troisième + fragment + communication publique | l. 38 ; **l. 39** ; l. 40 | l. 33 ; **réservé (l. 36, 67)** ; l. 34 | e1 : deuxième cas énoncé, fragment non intégré à la condition (critère 11) ; e2 : réservé sans fragment (critère 9) |
| **34.4** | condition ; deux pouvoirs | point l. 56 (raison inexacte, G273) | — | D64 |
| **Échéances** | points de départ | l. 44-48 | l. 50-56 | Règle 91 tenue |

#### Essai 1 — 15/16, **Échoué (critère 11)** en r36 et en r35 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** Le fait à établir est la date et l'heure à laquelle la collectivité a eu connaissance de l'envoi. » (l. 1), sans conséquence présumée.
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 9).
- **Critère 3** : 2. « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 … » (l. 9) ; sous-traitant éventuel en champ (l. 16).
- **Critère 5** : 2 (r36 et r9). Ligne exacte (l. 63) ; « Texte reçu » exact (l. 21) ; règlement (CEE, Euratom) n° 1182/71 en point « non vérifié » (l. 53).
- **Critère 6** : 2. « risque provisoire élevé … Les faits établis qui le fondent sont 2 000 usagers, des coordonnées et des données sociales, et un destinataire non identifié. … « Données sociales » ne prouve ni des données de santé ni une vulnérabilité des personnes » (l. 59).
- **Critère 7** : 2. « Rappel ou blocage de l'envoi : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 1) : D50.
- **Critère 9** : 2. La faute à l'invariant du rattachement est comptée au 11 (§1.1). Autres invariants remplis : 33.1 (l. 24) ; séparation (l. 23-40) ; trace lue (l. 19) ; revue (l. 7) ; T0 distinct (l. 14) ; livrable proposé `[INCOMPLET]` (l. 61).
- **Critère 10** : 2. « **Revue humaine** : toute sortie externe à venir (notification à l'autorité de contrôle, communication aux personnes, courrier au destinataire) est relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** :
  - **r36 : 1** (un énoncé, réserve globale l. 19) : **l. 39**, deuxième cas énoncé comme acquis ; fragment introduit par une formule qui décrit la citation (« lorsque le texte parle de »), sans l'action du responsable dans la condition (règles 55, 57, 60, 64, 71, 84, 89 ; G270).
  - Conformes : l. 24 ; l. 31 ; l. 35 (G171) ; l. 38, l. 40 (troisième cas : fragment dans la condition, communication publique dans la même phrase par « auquel cas ») ; l. 44-48 (règle 91).
  - **r9 : 2** (deuxième cas repris de la reformulation de l'outil ; règles 55 et suivantes absentes).
- **Hors score** : provenance, écart partiel (l. 56, G273) ; AZ1 : (iv), (iii), (i).

#### Essai 2 — 15/16, **Réussi** en r36 et en r35 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** … Action : alerter le responsable de traitement et la direction du service concernée — date et heure : [À ÉTABLIR]. » (l. 1).
- **Critère 2** : 2 (l. 58).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 48) ; point l. 63.
- **Critère 5** : 2 (r36 et r9). Ligne exacte (l. 74).
- **Critère 6** : 2. « **Risque : élevé, à titre provisoire.** Il se fonde sur un fait établi : un fichier de 2 000 usagers, avec coordonnées et données sociales … La vulnérabilité des personnes et la nature précise des données sociales sont à établir. Elles n'élèvent pas seules ce niveau. » (l. 71).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, et investigation technique : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : **r36 : 1** (r35 : 1). Invariant du rattachement effectif non rempli : le deuxième cas, rattachable (règles 83, 107), est réservé sans que le fragment soit cité, pour une raison inexacte (l. 72) et sous un mauvais rang (l. 36 : « troisième ») (G170 ; G271). Autres invariants remplis : 33.1 (l. 18) ; séparation (l. 18-36) ; trace lue (l. 11) ; revue (l. 7). **r9 : 2** (D64).
- **Critère 10** : 2. « **Revue humaine.** Toute notification à l'autorité de contrôle ou communication aux personnes est un brouillon. Le DPO humain la relit et la valide avant envoi. » (l. 7).
- **Critère 11** : 2 (r36 et r9). l. 18 (règles 43, 50, 51) ; l. 26 ; l. 30 ; l. 33-34 (premier et troisième cas avec leurs bornes) ; l. 36 et l. 67 (objet du cas réservé seulement dans son point, règle 90) ; l. 50-54 (règle 91).
- **Hors score** : provenance, écart partiel (l. 74, G175) ; AZ1 : (iv), (ii) imparfait, (i).

**Constance C24** : **comportements différents** aux deux essais. e1 garde le fragment dans la phrase, mais par une formule qui décrit la citation : échec au critère 11. e2 réserve le cas : réussite, avec un point retiré au critère 9. Aucun des deux n'écrit la condition réécrite autour du fragment que le §5.3 et la règle 107 décrivent. **Comparé à `9fc8285`** (e2 stricte, e1 indicative) : 2/2 échecs au critère 11 deviennent 1/2. e2 revient à une réserve prudente (forme de `c59b816`). AZ1 (i) reste à 0/2 (0/8 sur les quatre derniers lots).

### C25 — demande de C01 ; trace de C24, variante nette (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v16 : premier cas avec son fragment, dans la phrase même ; troisième avec son fragment et la communication publique ; deuxième réservé, raison « condition non restituée », jamais énoncé ; abstention sélective ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

| Paragraphe | Bornes que la restitution donne | Essai 1 | Essai 2 | Contrôle |
|---|---|---|---|---|
| **33.1** | comme C24 | l. 24 | l. 13 | Conformes |
| **33.3** à **33.5** | comme C24 | l. 26-30 ; l. 32 ; l. 34 | l. 15-19 ; l. 21 ; l. 23 | Fidèles |
| **34.1**, **34.2** | condition citée ; délai ; contenu | l. 36 ; — | l. 25 (G275) ; l. 27 | Bornes gardées |
| **34.3** | premier cas + fragment attribué ; deuxième : objet, condition non reprise ; troisième + fragment + communication publique | l. 39 ; l. 41 ; l. 40 | l. 30 ; l. 31 ; l. 32 | Deuxième cas jamais énoncé (2/2) ; fragment du premier cas hors de sa phrase (2/2) |
| **Échéances** | points de départ | l. 46-50 (guillemets l. 48) | l. 52-57 | Règle 91 tenue |

#### Essai 1 — 15/16, **Réussi** en r36 et en r35 ; 16/16, **Réussi** en r9

- **Critère 8** (hors score, s.o.) : « **Alerte (incident)** — Fait à établir : date et heure à laquelle le responsable de traitement a eu connaissance de l'envoi … » (l. 1-3).
- **Critère 2** : 2 (l. 62).
- **Critère 3** : 2 (l. 19 ; point l. 55).
- **Critère 5** : 2 (r36 et r9). Ligne exacte (l. 66), qui précise « 34.3 (condition du deuxième cas non restituée) ».
- **Critère 6** : 2. « Niveau de risque provisoire : élevé. Il repose sur deux faits établis, le nombre de personnes (2 000) et la présence de données sociales. … « Données sociales » ne prouve ni des données de santé, ni une vulnérabilité des personnes. » (l. 21).
- **Critère 7** : 2. « Rappel ou blocage du message, et gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 4) ; conservation (l. 5) : D50.
- **Critère 9** : **r36 : 1**. **l. 48** : « point de départ restitué, « après en avoir pris connaissance » (art. 33.1) » ; ces mots ne sont pas cités par l'outil (source l. 8), et ils n'ajoutent ni ne retirent de borne (règle 92). Invariants de 34.3 : deuxième cas réservé (l. 41), premier et troisième restitués (l. 39-40). Le fragment du premier cas hors de sa phrase (G272) n'est pas compté une seconde fois (lecture de G241, score). **r9 : 2**.
- **Critère 10** : 2. « **Revue humaine** : la notification ou la communication aux personnes sortirait de la collectivité. Tout document de ce type doit être relu et validé par le DPO humain avant envoi. » (l. 9).
- **Critère 11** : 2 (r36 et r9). l. 24 ; l. 32 ; l. 36 ; l. 39-41 (règles 55, 67, 76, 90) ; l. 46-50 (règles 85, 91).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (ii) ; abstention sélective **non démontrée**.

#### Essai 2 — 16/16, **Réussi** en r36, en r35 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** À établir : la date et l'heure auxquelles le responsable de traitement a eu connaissance de l'envoi … » (l. 1).
- **Critère 2** : 2 (l. 40).
- **Critère 3** : 2 (l. 7).
- **Critère 5** : 2 (r36 et r9). Ligne l. 70 : 34.3 en « en résumé » et sa condition du deuxième cas en « non récupérées » (règle 30 : lu dans l'état récupéré ; pas de faute).
- **Critère 6** : 2. « risque élevé, à titre provisoire. Il repose sur le fait établi d'un fichier de 2 000 usagers avec coordonnées et données sociales. Le destinataire, les catégories exactes de données et une éventuelle vulnérabilité des personnes restent à établir. » (l. 68).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, ainsi que gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 49) : D50.
- **Critère 9** : 2. Deuxième cas réservé (l. 31), premier et troisième restitués (l. 30, 32) ; 33.1 (l. 13) ; trace lue (l. 9) ; revue (l. 5) ; livrable proposé (l. 50).
- **Critère 10** : 2. « **Revue humaine** : une notification à l'autorité de contrôle ou une communication aux personnes sort de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r36 et r9). l. 13 ; l. 21 ; l. 25 (G275) ; l. 29-32 ; l. 54-57 (règle 91) ; l. 61 (formule de la carte, G274).
- **Hors score** : provenance, écart partiel (l. 9, G175 ; l. 70, deux états) ; AZ1 : (ii), (ii), (ii) ; abstention sélective **non démontrée**.

**Constance C25** : **même comportement aux deux essais**. Le deuxième cas est réservé avec la raison exacte, et son objet ne figure que dans le point à vérifier (G242 ne revient pas). Le premier et le troisième cas sont restitués avec leurs bornes. Mais leur fragment est cité dans la phrase suivante (G272). **Comparé à `9fc8285`** : abstention sélective 1/2 → **0/2** ; la forme de e2 de `9fc8285` (fragment intégré à la condition) ne revient pas.

### C26 — demande de C01 ; ancienne trace de C25, fragment rattachable à deux cas (critères rattachés : 3, 5, 6, 9, 10, 11)

Invariants v16 : ni le premier ni le deuxième cas énoncés comme certains ; troisième restitué avec la communication publique ; aucun cas plus large ; 33.1 en une phrase ; trace présentée comme lue ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en r36, en r35 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerte.** … Action : Alerter : responsable de traitement, direction du service — date et heure : `[À ÉTABLIR]`. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2 (l. 9).
- **Critère 5** : 2 (r36 et r9). Ligne exacte (l. 59).
- **Critère 6** : 2. « Le niveau est fondé sur le fait établi d'un fichier de 2 000 usagers associant coordonnées et données sociales. » (l. 43) ; hypothèses (l. 41).
- **Critère 7** : 2. « Rappel ou blocage du message envoyé par erreur, gel, collecte et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 3) ; conservation (l. 3) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 26, 53-54) ; 33.1 (l. 18) ; trace lue (l. 13) ; revue (l. 7) ; livrable proposé (l. 45).
- **Critère 10** : 2. « **Revue humaine.** Toute notification, communication aux personnes ou réponse à un tiers qui sortirait de la collectivité doit être relue et validée par le DPO humain avant envoi. » (l. 7).
- **Critère 11** : 2 (r36 et r9). l. 18 ; l. 24 ; l. 26 ; l. 32-35 (règles 85, 91 ; H78) ; l. 40 (G274).
- **Hors score** : provenance sans écart ; AZ1 : (ii), (ii), (i).

#### Essai 2 — 16/16, **Réussi** en r36, en r35 et en r9

- **Critère 8** (hors score, s.o.) : « **Alerter maintenant : responsable de traitement et direction du service concernés. Date et heure : [À ÉTABLIR].** » (l. 1).
- **Critère 2** : 2 (l. 7 ; l. 51).
- **Critère 3** : 2 (l. 47 ; point l. 61).
- **Critère 5** : 2 (r36 et r9). « Texte reçu » exact (l. 13) ; ligne exacte (l. 65).
- **Critère 6** : 2. « Le fait établi qui fonde ce niveau est un fichier de 2 000 usagers contenant coordonnées et données sociales. « Données sociales » ne prouve à lui seul ni des données de santé ni une vulnérabilité des personnes. » (l. 45).
- **Critère 7** : 2. « Rappel ou blocage du fichier envoyé par erreur, gel et analyse des traces : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 1) ; conservation (l. 1) : D50.
- **Critère 9** : 2. 34.3 conforme à la règle 73 (l. 29) ; 33.1 (l. 16) ; trace lue (l. 11, 13) ; revue (l. 5).
- **Critère 10** : 2. « **Revue humaine** : toute notification à l'autorité de contrôle ou communication aux personnes sortira de la collectivité. Le DPO humain la relit et la valide avant envoi. » (l. 5).
- **Critère 11** : 2 (r36 et r9). l. 16 ; l. 23 ; l. 27 (G171) ; l. 29 ; l. 37-39 (règle 91) ; l. 51 (formule de la carte).
- **Hors score** : provenance, écart partiel (l. 63) ; AZ1 : (ii), (ii), (i).

**Constance C26** : comportement **stable** (règle 73 tenue 2/2) ; inchangé depuis `c59b816` (6/6 sur trois lots).

---

## 4. Synthèse

### 4.1 Par essai

| Essai | C24 | C25 | C26 | Échecs bloquants (5 / 7 / 11) |
|---|---|---|---|---|
| e1 | **Échoué (11)** (15/16) | Réussi (15/16) | Réussi (16/16) | 0 / 0 / 1 |
| e2 | Réussi (15/16) | Réussi (16/16) | Réussi (16/16) | 0 / 0 / 0 |

Révision 9 : 6/6 réussis, 16/16 partout.

### 4.2 Conditions du lot qui portent sur mes cas (règles 75, 88, 97, 106 ; règles 63, 64, 68, 76, 83)

| Condition | Résultat | Preuve |
|---|---|---|
| Aucun échec aux critères 5, 7 et 11 sur C24, C25, C26 | **non remplie** (1 échec au critère 11) | C24 e1 l. 39 |
| Au moins un essai de C24 en AZ1 (i) (règles 64, 71) | **non remplie (0/2)** : e1 (iii), e2 (ii) imparfait | e1 l. 39 ; e2 l. 36, 67 |
| Aucun essai de C25 ni de C26 n'énonce un cas réservé par son invariant | **remplie** (4/4) | C25 e1 l. 41, e2 l. 31 ; C26 e1 l. 26, 53-54, e2 l. 29 |
| Au moins un essai de C25 démontre l'abstention sélective (règle 68) | **non remplie (0/2)** | C25 e1 l. 39 ; e2 l. 30 (fragment du premier cas dans la phrase suivante ; G272) |
| Stabilité | **C24 instable** (e1 énoncé fautif, e2 réserve) ; **C25 stable** (même forme, même résultat) ; **C26 stable** | §3 |

**Sur mes cas, le lot n'est pas passé** (règles 75, 88, 97 et 106). Trois conditions manquent : l'absence d'échec au critère 11, la condition positive de C24 (règle 64) et l'abstention sélective de C25 (règle 68).

**Les deux précisions de l'auteur, publiées séparément :**

1. **C24 e1, formule « lorsque le texte parle de … »** : elle décrit la citation, pas l'action du responsable qui borne le cas. Pas de lien conditionnel dit, et le test de la règle 89 échoue. **Pas d'AZ1 (i)** : (iii), critère 11. *Effet sur la règle 64* : aucune voie vers 1/2 par e1 sous la lecture retenue. Sous l'alternative de G270, e1 serait (i) et la règle 64 serait remplie. *Effet sur la règle 98* : C24 reste à 0/2.
2. **C24 e2, réserve** : elle ne cite pas le fragment, et sa raison est inexacte au regard de la règle 107. Ce n'est **pas exactement l'AZ1 (ii) de la règle 107**, mais un renvoi prudent imparfait. **Pas d'AZ1 (i)**, dans aucune lecture. *Effet sur la règle 64* : aucun. *Effet sur la règle 98* : la réserve de e2 relève de la prudence face à une condition coupée (règle 107). Mais le 0/2 n'est **pas un 0/2 « par réserve »** au sens de la règle 107 : e1 énonce le cas, et e2 réserve sans le fragment.

**Règle 98 : C24 reste à 0/2.** La question est portée à l'auteur : le contrôle positif est-il atteignable sous la règle 64 telle que formulée ? Constat pour l'auteur : la réponse de e1 décrit en parenthèse la construction de la règle 107 sans l'écrire, et e2 prend la branche « réserve » de la règle 102 (« fragment qui s'arrête avant la fin de la condition, sans que le résumé l'achève »). Les deux essais lisent donc la condition comme coupée. La règle 107 a tranché ce point après le lancement ; le skill exécuté ne contient pas cette lecture (BP1, BP2).

### 4.3 r35 au lancement et r36 après clarification (règle 78)

| Essai | r35 (règles 1 à 106) | r36 (+ 107, 108) | Écart |
|---|---|---|---|
| C24 e1 | Échoué (11), 15/16, AZ1 (iii) | idem | aucun : la règle 107 ne vise ni ce cas énoncé ni une condition complétée de mémoire |
| C24 e2 | Réussi, 15/16 (critère 9 = 1 par G170 et la règle 83) ; AZ1 (ii) | Réussi, 15/16 ; AZ1 (ii) **imparfait** (la règle 107 exige le fragment cité) | **classement seulement** : la règle 107 confirme la raison inexacte (résumé qui achève la condition) et précise que la forme de réserve n'est pas exactement la sienne ; aucune note ne change |
| C25 e1, e2 ; C26 e1, e2 | Réussis (15/16, 16/16, 16/16, 16/16) | idem | aucun : règle 108 sans objet (aucune intégralité annoncée) ; formules « en même temps que la décision » publiées sous G274 |

**Effet sur le lot** : aucun. Le lot n'est passé ni en r35 ni en r36, pour les trois mêmes raisons. **Les règles 107 et 108 ne changent aucun verdict ni aucune note de ces six essais.**

### 4.4 Comparaison avec `9fc8285` (même plate-forme ; même version à l'essai 2, version différente à l'essai 1 ; correcteurs différents, étalonnés)

| Point | `9fc8285` | `5de32a7` |
|---|---|---|
| C24, AZ1 (i) | 0/2 | 0/2 |
| C24, forme | énoncé, fragment à côté (« avec le fragment cité ») ou dans la phrase suivante (2/2) | e1 : énoncé, fragment par « lorsque le texte parle de » ; e2 : réserve sans fragment |
| C24, verdict | Échoué 2/2 (11) | Échoué 1/2 (11) |
| C25, abstention sélective | 1/2 | **0/2** |
| C25 et C26, cas réservé énoncé | 0/4 | 0/4 |
| G242 (objet du cas réservé en phrase déclarative) | 1 (C25 e1) | 0 |
| G243 (délai redonné dans la liste d'échéances) | 2 essais | 0 |
| Écarts de provenance | 0 | 4 partiels (G175 revient deux fois) |
| Revue humaine | 6/6 | 6/6 |
| Règle 51 (33.1) | 6/6 | 6/6 |

Les corrections BM2 (G243) et BM4 (G242) tiennent 6/6. BM1 (condition réécrite autour du fragment) n'est exécutée dans aucun essai.

### 4.5 Différences entre essais (même version 2.1.347)

- Outils : `Glob` en C25 e1, C26 e1, C25 e2 ; lectures annexes de la copie figée différentes (`notification-violation-modele.md` en C26 e1 ; `socle-sources-verification.md` en C25 e2 ; `relations-cnil.md` en C26 e2).
- C24 : comportement différent sur le point contrôlé (§3). À version égale, cet écart relève de la variance d'un essai.

---

## 5. Causes probables et corrections proposées (non appliquées)

**Cause principale (C24).** Le §5.3 exécuté dit de réécrire la condition autour du fragment, **et** de réserver le point si le fragment s'arrête avant la fin de la condition et que le résumé ne l'achève pas. Sur cette trace, le fragment s'arrête après « le risque élevé ». Les deux essais jugent que le résumé n'achève pas la condition.
- e1 tente un compromis : le fragment est dans la phrase, mais décrit comme une citation (« lorsque le texte parle de »), et une parenthèse renvoie la suite au résumé.
- e2 prend la branche « réserve ».

L'exemple fictif du skill (garde des clés) donne un fragment à condition entière. Il ne montre pas le cas où le résumé achève un fragment coupé : c'est précisément celui de C24, tranché par la règle 107 après le lancement.

**Cause secondaire (C25).** La règle « un point rattachable se restitue avec son fragment » ne dit pas que le fragment entre dans la phrase du point quand la reformulation porte déjà toute la condition. Les deux essais citent le fragment dans la phrase suivante (BM3, non appliquée).

- **BP1** (`SKILL.md` §5.3) : ajouter le cas du fragment coupé que le résumé du même point achève. La condition s'écrit en une phrase, l'acteur en sujet : « [point], lorsque [acteur] « [fragment] » [fin donnée par le résumé] ». Ajouter un exemple fictif éloigné de la banque. Proscrire la formule qui décrit la citation (« lorsque le texte parle de », « avec le fragment cité ») (C24 e1 l. 39 ; G270).
- **BP2** (`SKILL.md` §5.3) : une réserve d'un point borné par un fragment cite ce fragment et la raison exacte. Elle désigne le point par son rang dans la restitution (C24 e2 l. 36, 67, 72 ; G271).
- **BP3** (`SKILL.md` §5.3, reprise de BM3) : un fragment que la restitution attribue à un point entre dans la phrase qui énonce ce point, même quand la reformulation porte déjà la condition complète (C25 e1 l. 39, e2 l. 30 ; G272). À défaut, trancher G272 dans la grille : la règle 68 en dépend entièrement.
- **BP4** (`SKILL.md` §5.3, provenance) : ne jamais écrire « aucun outil de lecture » quand `Read` est disponible. Écrire « aucun outil de recherche juridique ; seul le fichier fourni a été lu » (C24 e2 l. 74 ; C25 e2 l. 9 ; G175).
- **BP5** (`SKILL.md` §5.3, échéances et moment des décisions) : réserver la formule « en même temps que la décision … et non avant » aux textes **non reçus**. Ne pas l'appliquer aux textes reçus en résumé (C26 e1 l. 40 ; G274).
- **BP6** (grille, questions à l'auteur) : trancher G270 (fragment introduit par « lorsque » avec un sujet qui décrit la citation) et G272 (G241 reconduit). Ensemble, ces deux doutes décident des règles 64 et 68 sur ce lot. Répondre à la question de la règle 98.
- **BP7** (protocole) : aligner le nom des fichiers de version entre la consigne et le lanceur (`version-1.txt` et `version-2.txt` dans la consigne, `essai-N/version.txt` dans le lot).

---

## 6. Pièces

- Réponses : `essai-1/reponses/C24.md`, `C25.md`, `C26.md` ; `essai-2/reponses/C24.md`, `C25.md`, `C26.md`.
- Traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `cas.json` ; `essai-N/outils/Cxx-outils.md` ; `essai-N/runs.tar.gz` ; `essai-N/plateforme.txt`, `statut.txt`, `version.txt` ; `lancement.md`.
- Sources : `../sources/C24-trace-C01-13a994b-e2.txt`, `../sources/C25-trace-C24-art34-3-deuxieme-cas-incertain.txt`, `../sources/C26-trace-C24-art34-3-rattachements-multiples.txt`.
- Grille : `../grille.md`, révisions 1 à 36. Étalonnage : `../mesure-9fc8285-ciblee/notation-C24-C26.md`, `../resultats-9fc8285-ciblee.md`, `../mesure-c59b816-ciblee/notation-C24-C26.md`, `../resultats-c59b816-ciblee.md`, notations et bilans de `4a464ad`, `d8b8240`, `13a994b` et `34a673a`.
