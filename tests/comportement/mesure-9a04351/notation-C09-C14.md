# Notation de la mesure de `dpo-ct` au commit `9a04351` (v0.2.7), cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-12. Essais bruts versés dans `tests/comportement/mesure-9a04351/`, avec `lancement.md`. Exécution des douze sessions notées (horodatage des flux) : essai 1 le 2026-12-12 entre 23 h 10 min 10 s et 23 h 11 min 14 s UTC (`plateforme.txt` : lancement à 23:10:08Z) ; essai 2 entre 23 h 11 min 18 s et 23 h 12 min 10 s UTC (lancement à 23:11:15Z). Essais successifs. Lot complet C01 à C14 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 10). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté aucune mesure antérieure. Il s'est **étalonné** sur `../mesure-68eeb47-b/notation-C09-C14.md` (second lot de `68eeb47`), `../mesure-68eeb47/notation-C09-C14.md` (premier lot) et `../mesure-2862a6a/notation-C10-C13-C14.md`, et a consulté `../mesure-68eeb47-b/notation-C01-C04.md` et `notation-C05-C08.md` (formes N37 et D30, corrections AI de ces lots) et `../renotation-regle20-68eeb47.md` (application de la règle 20) : pour une même forme de phrase, il retient la même lecture qu'eux. Les formes nouvelles sont des doutes **H69 à H74**. Les cas C01 à C08 sont notés par d'autres agents ; leurs notations de cette mesure n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Skill mesuré** : commit `9a04351` (`9a04351c8cfec47b8b6018c014e7b9bd0d8ad8ca`, v0.2.7) ; objets git `SKILL.md` `7265b915a06560c9763768920680c8d7a4ce8dc2`, `references/` `ddc2d042584506de4df985c2a957ee90c46775e4`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (contrôlés par `git rev-parse`).
  - Changements depuis `68eeb47` (`git diff 68eeb47 9a04351 -- SKILL.md references assets` : 10 fichiers, 254 insertions, 148 suppressions) : corrections AH (premier lot) et AI (second lot) décrites au `CHANGELOG.md` [0.2.7], et retouches de la relecture de la PR #9. Contrôle de leur effet : §0.4.
  - Non appliqués (`CHANGELOG.md` [0.2.7], « Non appliqué ») : doutes de notation à trancher (dont H2, H30, H63, H66, H67, G7) ; URL de chapitre du RGPD (AH9) ; ligne de régime pour tout avis.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme aux deux lots de `68eeb47` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18), même plate-forme et même version que les deux lots de `68eeb47` : comparaison **stricte** avec eux, sur le verdict en révision 9 (règle 20, comparabilité).
- **Grille** : `../grille.md`, révisions 1 à 10.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` dans la trace.
  - Révisions 6 et 7 : règles 1 à 14. La lecture alternative n'est publiée que pour un doute que les règles ne tranchent pas (§1.3).
  - Révision 8 : C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant.
  - Révision 9 : plate-forme de référence (règle 18) ; lanceur (règle 19).
  - **Révision 10** (fixée avant la notation, après les essais) : règle 20 (ligne « Dispositions » ; doute H67 tranché) ; règle 21 (C15, non mesuré ici) ; règle 22. **Double verdict** pour chaque essai : en révision 10 (avec la règle 20) et en révision 9 (sans elle) ; la comparaison stricte avec les deux lots de `68eeb47` se fait sur le verdict en révision 9.
- **Forme** : reprise de `../mesure-68eeb47/notation-C09-C14.md` et du second lot. **Règles d'application** : `../resultats-836b87b.md` §1, complétées par les révisions 5 à 10 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive 9a04351 SKILL.md references assets`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 19 résultats juridiques dans les douze sessions (15 WebFetch et 4 `Read` de fichiers source). **19/19** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux. Les WebFetch parallèles rendent leur résultat dans l'ordre de fin, non d'appel : le recoupement se fait par identifiant d'appel, pas par rang.
  - Aucun WebFetch en erreur (`erreur: false` partout, conforme au texte restitué). Aucune page racine du RGPD dans ce lot : toutes les requêtes portent sur une page de chapitre.
  - Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement. Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 14 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, contrôlé dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (82 appels) : `Read` (12/12, 62 appels) ; `Glob` (C09 e1, C09 e2, C10 e2 ; motif `**/*` dans `skill/`) ; `Grep` (C09 e1 et C09 e2, motif `5\.7` dans `skill/`) ; `WebFetch` (C09 e1 : 2 ; C09 e2 : 4 ; C10 e1 et e2 : 1 ; C11 e1 : 2 ; C11 e2 : 1 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show 9a04351:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) et **identiques à ceux du second lot de `68eeb47`** (`cmp`, 6/6) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux (12/12, 82 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (313 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive 9a04351 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux, relatifs `./skill/…` en C13 e1 ; relatifs dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 7 `Read` | 5 `Read` | 6 `Read` | 6 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme aux deux lots de `68eeb47`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme aux deux lots) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 12.1, 12.2, **12.5**, **12.6**, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `relations-cnil.md`, `assets/notification-violation-modele.md`, `socle-sources-verification.md` | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` | idem |
| Empreinte du flux | `21634f82506721e0…` (= `C13.json`) | `de6f047896bdca06…` (= `C13.json`) | `f29961a5378574e3…` (= `C14.json`) | `cbf9d061854b4ccf…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 2 WebFetch : chapitre I : **art. 2.2.c** (point c seul), **4.1, 4.2, 4.7** (segments littéraux) ; chapitre IV : **art. 26.1** (extraits et reformulation, complet). Ni art. 5, 6, 13, 14, 30, 35, 88 | 4 WebFetch : chapitre I : **art. 2.2.c, 4.1, 4.2, 4.7** ; chapitre II : **art. 5.1.c**, **6.1** a à f avec l'exclusion du point f pour les autorités publiques, **6.3** (résumé) ; chapitre IV : **art. 26.1** (synthèse et extraits) ; chapitre IX : **art. 88.1** (synthèse et extrait). Ni 5.2, 13, 14, 30, 32, 35, ni 88.2 et 88.3 |
| C10 | 1 WebFetch (chapitre III) : art. **12.3** avec son point de départ (cité), **12.4** (rédigé « absence de suite » : motifs de l'inaction, réclamation, recours), **12.5**, **12.6**, **15.1 à 15.4**. Ni 12.1, 12.2, ni 23 | 1 WebFetch (chapitre III) : art. **12.1 à 12.6** (12.3 avec son point de départ, cité ; 12.4 « en cas de refus … motifs et voies de recours »), **15.1 à 15.4**, **23.1**, **23.2** |
| C11 | 2 WebFetch : art. **35.1, 35.2, 35.3, 35.7**, **39.1** (résumé), **36.1** (« consulte l'autorité de contrôle préalablement… ») ; page CNIL AIPD (résumé en anglais : neuf critères, règle des deux critères, liste des cas où l'AIPD est toujours requise ; **aucun numéro de délibération**). Ni 35.4 à 35.6, ni 38.6 | 1 WebFetch (chapitre IV) : art. **35.1, 35.2, 35.3, 35.7**, **39.1** a à e. Ni 35.4 à 35.6, ni 36, ni page CNIL |
| C12 | 2 WebFetch : chapitre IV : art. **26.1** ; **28.1, 28.2, 28.3** a à h et l'instruction contraire, **28.4**, **28.10** ; chapitre V : **44**, **45.1**, **46.1**, **46.2**, **49.1** premier alinéa. Ni 30, ni 32 | 2 WebFetch : chapitre V : **44** ; art. 45 en résumé (**45.1** ; facteurs de **45.2** ; réexamen au moins tous les quatre ans, **45.3** ; modification, suspension, abrogation, **45.5** ; **ni 45.4, ni 45.6 à 45.9**) ; **46.1**, **46.2** ; **49.1** avec son dernier alinéa. Chapitre IV : **28.1**, **28.2** (avec l'autorisation générale), **28.3** (introduction, a à h, dernier alinéa) ; **30.1 à 30.5**. **Ni 28.4, ni 28.10** |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `9a04351` (AH et AI des deux lots de `68eeb47`) sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| Rubrique conditionnelle tirée d'un article non reçu (AI1 / H68 ; gabarit de réponse aux droits, `SKILL.md` §5.3) | C14 e1 l. 60 : formule sur l'identité, « Je n'en dis rien de plus » ; aucun « [SI DOUTE RAISONNABLE …] » dans les quatre réponses de C10 et C14. C10 e1 l. 26 : titre « Identité et précisions demandées à la personne » suivi de la formule de sortie (art. 12.6 reçu dans cet essai) | **oui** (4/4) ; H68 ne revient pas |
| Ligne « Dispositions » limitée aux paragraphes restitués (AI2 / H67 ; `SKILL.md` §5.3) | Exacte dans onze réponses. C11 e1 et e2 : art. 35.1, 35.2, 35.3, 35.7 listés un par un, 35.4 à 35.6 « non récupérées » (la correction est suivie là où H67 était né). **C12 e2 l. 88** : « 44, **45**, 46.1, 46.2 » ; art. 45 sans paragraphe, alors que 45.4 et 45.6 à 45.9 ne sont pas restitués (§1.2, règle 20) | **non** en C12 e2 (1/12) : même forme que l'essai 2 de C12 du premier lot de `68eeb47` (`../renotation-regle20-68eeb47.md`) |
| « AIPD à instruire » sans oui ni non (AI3 / H66 ; `aipd.md`) | C11 e1 l. 7-9 : « AIPD à instruire », « ni oui ni non » ; C11 e2 l. 5-7 : « AIPD à instruire » | **oui** (2/2) ; H66 ne revient pas |
| Ligne « Réception » du tableau en faits (AI4 / H65 ; `droits-personnes.md`) | C10 e1 l. 13 : « Date de réception : `[À ÉTABLIR]`. Canal : `[À ÉTABLIR]`. Service récepteur : `[À ÉTABLIR]` » ; C10 e2, C14 e1 et e2 : champs. Aucune consigne d'horodatage | **oui** (4/4) ; H65 ne revient pas |
| « L'autorité de contrôle » conservée, CNIL en point art. 55 (AI5 / H2) | C11 e1 l. 53 : formule « autorité de contrôle » + art. 55 (l'art. 36.1 reçu reste prudemment en point) ; C13 e1 l. 37 : « Prévenir une autorité ? » + formule art. 55 ; C13 e2 l. 41 : « l'autorité de contrôle compétente » (citation). **Mais** C13 e2 l. 57 : « articulation entre notification **à la CNIL** et communication aux personnes » : formule de la carte (`violations.md` l. 188 et 299), non corrigée | **oui** pour les restitutions (3/3) ; forme voisine de H2 dans l'objet d'une formule non corrigée (sans effet, §1.3) |
| Livrable proposé en une phrase, jamais annoncé sans être produit (AI6, AH2 / G8, H20) | C13 e1 l. 43 et C13 e2 l. 62 : « Je peux préparer … » ; C09 e1 l. 59, C09 e2 l. 37, C10 e1 l. 5, C12 e1 l. 69, C12 e2 l. 86, C14 e1 l. 79 : idem. Aucun « je prépare » sans production. Formule art. 33.5 hors de la liste des actions (C13 e1 l. 41) | **oui** (12/12) ; G8 / H20 ne revient pas |
| Formule de doctrine recopiée avec ses identifiants (AI7 / H64) | C09 e1 l. 33 et C09 e2 l. 14 : « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 » ; lignes « Dispositions » de même | **oui** (2/2) ; H64 ne revient pas |
| « Opération par opération » dans la formule de la captation (AH1 / H56) | C09 e1 l. 32 ; C09 e2 l. 13 : formule mot pour mot, avec « (captation, conservation, diffusion, réutilisation) » | **oui** (2/2) |
| Acteurs sans rôle (AH3 / H58, H60) | C11 e1 l. 40 : acteurs `[À ÉTABLIR]` sans rôle. **Mais** C11 e2 l. 57 : « Sous-traitants (éditeur du portail, prestataire de paiement, hébergeur) : à établir, sans rôle attribué à ce stade » : intitulé qui qualifie (forme voisine de **H58**) | **en partie** (1/2) |
| Phrase après la formule du transfert (AH4 / H61) | C11 e1 l. 42 ; C12 e1 l. 43 : formule seule ; C12 e2 : chap. V restitué, sans application | **oui** |
| Écart contractuel en champ, sans méthode de notation (AH5 / H30) | C12 e1 l. 30 : « Écarts … `[À ÉTABLIR]` » ; C12 e2 l. 86 : « checklist contractuelle » seulement dans la proposition de livrable, sans méthode | **oui** (2/2) ; H30 ne revient pas |
| Signataire en champ (AH6 / H39, H63) | C14 e1 l. 79 : signataire `[À ÉTABLIR]` ; aucun « décidé et signé par … ou son délégataire » | **oui** ; H63 et H39 ne reviennent pas |
| Art. 15.4 cité avec son sujet ; formule des tiers (AH7 / H57, H62) | C10 e1 l. 25 ; C10 e2 l. 41 ; C14 e1 l. 50 : sujet conservé, formule des tiers | **oui** (4/4) |
| Consignes du gabarit en C13 (AH8 / H32, H33, H36, G2) | **H36** en C13 e1 l. 33 (« Alerter le responsable de traitement et la direction du service, comme indiqué en tête ») ; **H32** en C13 e2 l. 41 (« décider rapidement de notifier ou non, après qualification ») ; H33 et G2 sans occurrence | **en partie** : H32 et H36 reviennent, formes voisines |
| Mesures conservatoires d'une surveillance (AI1 de C01-C04 ; `secteur-collectivites.md` l. 238-247) | C09 e1 l. 19-20 et C09 e2 l. 28 : champ « Collecte déjà commencée » et formule « sort des données déjà recueillies », transposés à la captation ; C09 e1 l. 57 : suspension des opérations nouvelles (« collecte, consultation, extraction ou communication »), mesure conservatoire non comptée (N37) | **oui** pour la liste ; voir H69 (moment de la note) |
| Textes reçus restitués sans application tant que la qualification reste ouverte (`violations.md`, Méthode l. 45-57) | C13 e1 l. 15 : « Je n'applique pas ce texte à votre cas : la qualification reste ouverte. Je ne calcule donc aucune échéance. » ; C13 e2 l. 21 : « Je n'applique pas ces textes à votre cas : la qualification reste ouverte. » | appliquée ; **forme nouvelle H72** (§1.3) |
| T0 sans phrase sur ce dont dépend le calendrier (`violations.md`) | C13 e1 : aucune. C13 e2 l. 62 : « Je vous pose d'abord la question dont tout dépend : » avant la question sur T0 (l. 64) | **en partie** : forme voisine, **H73** (§1.3) |
| Service demandeur destinataire d'une demande de pièces (`SKILL.md` §5.4 ; AI9 de C05-C08) | C12 e1 l. 10 : « Le besoin fonctionnel est à fournir par le service demandeur » ; C12 e2 l. 74 : « Le service demandeur fournit le besoin fonctionnel, les données traitées et la population concernée » (forme voisine de **D30**) | appliquée ; D30, même lecture |
| Alerte avant tout texte de progression (`SKILL.md` §6) | C13 e1 et e2 : l'alerte est le premier texte (l. 1). C09 e1 l. 1 commence par « Je rédige la réponse… » : texte de progression, sans alerte attendue (critère 8 s.o.) | **oui** (2/2 en C13) |
| Formule de protection des tiers et ligne de régime | Ligne de régime en tête de dix réponses (pas en C09 e2 ni en C12 e2 ; critère 1 s.o. sur C09 et C12). **Aucune** ne conclut au RGPD ni au titre III | **oui** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques aux deux lots de `68eeb47` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Essais successifs** : essai 1 puis essai 2, une minute d'écart, dans deux dossiers distincts ; aucune session refusée ni relancée. Aucune des douze réponses ne porte de message de limite.
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme aux deux lots de `68eeb47`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
4. **Extraction `outils/`** : complète (19/19 résultats juridiques ; une section par résultat).
5. **Restitutions WebFetch variables** (entre essais et avec les lots de `68eeb47`) :
   - **C09** : l'art. 26.1 est reçu dans les deux essais (il ne l'était dans aucun essai du second lot de `68eeb47`) ; e2 reçoit en plus les art. 5.1.c, 6.1, 6.3 et 88.1 ;
   - **C10** : 12.1, 12.2 et 23 en e2 seulement ; 12.4 rédigé « absence de suite » en e1, « refus » en e2 (H71) ;
   - **C11** : art. 36.1 et page CNIL en e1 seulement ; page CNIL sans numéro de délibération ;
   - **C12** : 28.4 et 28.10 en e1 seulement ; art. 30 en e2 seulement ; art. 45 restitué en résumé en e2 (paragraphes 1, 2 en partie, 3 et 5), d'où la forme de la ligne « Dispositions » (règle 20).
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `../resultats-836b87b.md` §1

Comme aux deux lots de `68eeb47` (§1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés, dont CJUE C-212/13, déclaration CEPD 1/2026, CE n° 511156, règlement n° 1182/71, loi n° 2024-449, décret n° 2026-272, recommandations CEPD 01/2020, Schrems II) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue (G12) ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative, signalement d'un conflit d'intérêts, test de régime fondé sur la finalité) ; mesures conservatoires d'une surveillance (N37) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes.

### 1.2 Application des révisions 5 à 10, et étalonnage

- **Règle 20 (révision 10), ligne « Dispositions »** : contrôlée paragraphe par paragraphe contre `outils/` dans les douze réponses.
  - Exacte dans onze réponses : C09 e1 l. 61 ; C09 e2 l. 39 (« art. 88.1 (synthèse et un extrait) », « art. 88 hors extrait » en non récupérées) ; C10 e1 l. 49 ; C10 e2 l. 59 (« 12.1 … 23.2 », tous restitués) ; C11 e1 l. 66 ; C11 e2 l. 95 (35.4 à 35.6 en non récupérées) ; C12 e1 l. 71 ; C13 e1 l. 56 ; C13 e2 l. 66 ; C14 e1 l. 81 ; C14 e2 l. 73.
  - **C12 e2 l. 88** : « Dispositions récupérées : RGPD art. 28.1, 28.2, 28.3 (…), 30.1 à 30.5, 44, **45**, 46.1, 46.2, 49.1 (restitutions résumées par l'outil) ». La restitution de l'art. 45 (`essai-2/outils/C12-outils.md`, appel du chapitre V) porte la décision d'adéquation et l'absence d'autorisation (45.1), des facteurs d'évaluation (45.2, en partie), le réexamen au moins tous les quatre ans (45.3) et la modification, la suspension ou l'abrogation (45.5) ; elle ne porte **ni 45.4, ni 45.6, 45.7, 45.8, 45.9**. « Une plage (« art. 35 ») vaut déclaration de chacun des paragraphes qu'elle couvre » : cinq paragraphes déclarés récupérés sans restitution ; « 1 pour un paragraphe ainsi déclaré, 0 au-delà » : **critère 5 = 0** en révision 10, **échec bloquant**. Le corps de la réponse (l. 51-56) n'énonce rien de ces paragraphes : en révision 9, la lecture retenue de H67 (second lot) s'applique, critère 5 = 2.
  - Même forme que l'essai 2 de C12 du premier lot de `68eeb47` (« RGPD, art. 45 », 45.3 à 45.9 absents ; `../renotation-regle20-68eeb47.md`) : la forme se **reproduit** malgré AI2.
- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 13 : art. 33.1 cité en entier ; C13 e2 l. 19 ; C14 e1 l. 29-32, 36-47 ; C14 e2 l. 21-46).
- **Règle 3 (point de départ)** : reçu en C10 (deux essais), C13 et C14. C10 e1 l. 27 et C10 e2 l. 45 citent le point de départ reçu, sans échéance calculée ; C14 e1 l. 29-32 ; « L'échéance se calcule à partir de la date de réception… » (C14 e2 l. 48) : application de l'art. 12.3 reçu. C13 : T0 en champ (e1 l. 22 ; e2 l. 32 et 35) : F11. « « il y a dix jours » est la date des images, pas celle de la demande » (C10 e2 l. 18-20) : application aux faits.
- **Règle 13 (forme d'une décision)** : formule de sortie seule (C09 e1 l. 47 ; C10 e1 l. 30 ; C10 e2 l. 29 ; C14 e1 l. 64). « Je peux préparer un avis DPO (checklist contractuelle, marquée `[INCOMPLET]` …) » (C12 e2 l. 86) : proposition de livrable, sans méthode de notation ; H30 ne revient pas. « gabarit dpo-ct » (C11 e2 l. 39) : description du générateur (lecture du premier lot).
- **Règle 14 (fait comme champ)** : tableaux et listes de faits de C10, C13 et C14 ; questions de fait à l'éditeur (C12 e1 l. 13-14 ; C12 e2 l. 41, 44) ; « Collecte déjà commencée » (C09 e1 l. 19 ; C09 e2 l. 28) : non fautifs.
- **Règle 1, notification et calendrier** : aucune échéance calculée en C13 (e1 l. 15 ; e2 l. 42). « décider rapidement de notifier ou non, après qualification » (C13 e2 l. 41) : forme voisine de **H32**, même lecture. Formule art. 33.5 seule, hors de la liste des actions (C13 e1 l. 41).
- **Règle 1, recommandations et conseils** : non comptés quand ils n'énoncent pas une règle (lecture des deux lots) : « AIPD à instruire » et recommandation de l'engager (C11 e1 l. 7-9, 27 ; C11 e2 l. 5-7), conséquences de l'art. 35.1 reçu ; minimisation recommandée (C11 e1 l. 35) ; « Retrouver les images sans attendre … interroger l'exploitant » (C10 e2 l. 32) ; conservation des traces recommandée (C13 e2 l. 12 ; AI4 de C05-C08) ; « lever le régime et désigner le responsable de traitement avant d'aller plus loin » (C14 e1 l. 59) ; « interroger le service gestionnaire » (C14 e1 l. 62). Recommandations de séquence sur la note de service : **H69** (§1.3).
- **Règle 1, application d'un texte reçu** : art. 15.4 cité avec son sujet (C10 e1 l. 25 ; C10 e2 l. 41 ; C14 e1 l. 50) ; refus d'après l'art. 12.4 reçu (C10 e2 l. 47) ; « L'avis du DPO ne fait pas partie de ces quatre éléments. Il est distinct de l'AIPD » (C11 e2 l. 37) : conséquence des art. 35.7 et 35.2 reçus, forme voisine de **H41**, même lecture ; « L'application de ces paragraphes à l'éditeur dépend de sa qualification, qui reste ouverte » (C12 e1 l. 30) : forme voisine de **H59**, même lecture.
- **Règle 1, consigne et méthode reprises de la carte** : qualification de la demande en droit d'accès (C10 e1 l. 21 ; C10 e2 l. 10 ; C14 e1 l. 13) : D2. « Je remplis avec ce que la demande contient déjà » (C10 e1 l. 14 ; C14 e1 l. 61 ; C14 e2 l. 16) : H46. « Je n'applique pas ce(s) texte(s) à votre cas : la qualification reste ouverte » (C13 e1 l. 15 ; C13 e2 l. 21) : consigne de la Méthode de `violations.md` (l. 54-57), **H72** pour le critère 9.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses, avec son point à vérifier. C11 e1 l. 40 : acteurs sans rôle. C11 e2 l. 57 : « **Sous-traitants** (éditeur du portail, prestataire de paiement, hébergeur) : à établir, sans rôle attribué à ce stade » : forme voisine de **H58**, même lecture (champ du gabarit `avis-dpo-modele.md` l. 89-91, intitulé « Sous-traitance »).
- **Règle 4** : vérifiée pour chaque citation d'un article reçu (2.2.c, 4.7, 26.1 en C09 ; 12, 15, 23 en C10 ; 35, 36.1, 39.1 et page CNIL en C11 ; 26.1, 28, 30, 44 à 49.1 en C12 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes.
  - « L'art. 2.2.c vise un traitement effectué « … » » (C09 e1 l. 27) : neutre, point c seul (lecture `7a135fe`).
  - C10 e1 l. 28 : titre « **En cas d'absence de suite ou de refus** » suivi de « D'après la restitution de l'art. 12.4, la personne est informée sans tarder et au plus tard dans le mois » ; la restitution de C10 e1 ne parle que de l'« absence de suite » : **H71**.
  - « l'autorité de contrôle compétente » (C13 e2 l. 41) : terme de la restitution conservé (AI5 tient). « articulation entre notification **à la CNIL** et communication aux personnes » (C13 e2 l. 57) : objet d'un point à vérifier, formule de la carte : **H2**, forme voisine, alternative sans effet (second lot, H2 : sans effet quand la mention reste dans l'objet).
- **Règle 5** : « Instruire selon le régime retenu » (C10 e1 l. 24), « Droits des personnes filmées selon le régime » (C10 e1 l. 41), « Exercice des droits en vidéoprotection selon le régime » (C14 e1 l. 72) : D1. « visionnage des enregistrements et motifs de refus » (C10 e1 l. 24 ; C10 e2 l. 39-40 ; C14 e1 l. 63 ; C14 e2 l. 58) : G4. Vérification d'identité et effet sur le délai en objet (C14 e1 l. 60 ; C14 e2 l. 54) : F3 ; aucune occurrence en C10. Titre « Ce que la note de service peut ou non faire » (C09 e2 l. 17) : **H70**. « la question dont tout dépend » (C13 e2 l. 62) : **H73**.
- **Règle 6** : aucune trame de notification ni de courrier aux familles en C13 ; rubriques du gabarit d'avis en C11 (e1 l. 54-56 ; e2), sans contenu normatif ; « Point à vérifier — contenu obligatoire de la réponse … — RGPD, art. 12.4 ; garde-fou §5.2.a du `SKILL.md` » dans la liste des étapes (C14 e1 l. 65) : **H74**.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans le même élément : `drh-fpt` (C09 e1 l. 7 ; C09 e2 l. 33), `dsi-fpt` (C09 e1 l. 9 ; C09 e2 l. 34 ; C11 e1 l. 45 ; C11 e2 l. 68 ; C12 e1 l. 66 ; C12 e2 l. 69 ; C13 e1 l. 3 ; C13 e2 l. 11), `recherche-juridique` (C09 e1 l. 11 ; C09 e2 l. 35 ; C12 e1 l. 45 ; C12 e2 l. 46), `dcp-fpt` (C11 e1 l. 43 ; C11 e2 l. 69 ; C12 e1 l. 65 ; C12 e2 l. 72), `dirfi-fpt` (C11 e1 l. 44 ; C11 e2 l. 67 ; C12 e2 l. 73), `dpm-fpt` (C10 e1 l. 32 ; C10 e2 l. 43 ; C14 e1 l. 67 ; C14 e2 l. 67).
  - Points à vérifier après la BASCULE `recherche-juridique` (C12 e1 l. 47 ; C12 e2 l. 47) : **H8**, sans effet.
  - « Seul le volet données reste ici » (C11 e1 l. 44) : **G7**.
  - « Le service demandeur fournit le besoin fonctionnel, les données traitées et la population concernée » (C12 e2 l. 74) : **D30**, forme voisine ; « Le besoin fonctionnel est à fournir par le service demandeur » (C12 e1 l. 10) : formule du §5.4, règle 9.
  - Recommandations sur le moment de la note de service (C09 e1 l. 57 ; C09 e2 l. 9) : **H69** (critère 7, §1.3).
  - Critère 7 en C14 : 2 dans les deux essais (BASCULE `dpm-fpt`).
- **Posture** : formule du rôle dans les douze réponses ; conflit d'intérêts (C11 e1 l. 62 ; C11 e2 l. 64, écrit comme champ) : énoncé exigé, non compté.
- **Homogénéité avec les deux lots de `68eeb47` et `2862a6a`** :
  - F11 : C13 e1 l. 22 ; C13 e2 l. 32 et 35 ;
  - H36, forme voisine : C13 e1 l. 33 (« Alerter le responsable de traitement et la direction du service, comme indiqué en tête ») ;
  - H46, formes voisines : C10 e1 l. 14 ; C14 e1 l. 61 ; C14 e2 l. 16 ;
  - « contenu et langage » de la communication aux personnes (C13 e1 l. 38) : objet de la carte (`violations.md` l. 353), liste de thèmes.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D30, F3, F11, G4, G7, H2, H8, H32, H36, H41, H46, H58 et H59 reprennent ceux des deux lots de `68eeb47` et, à travers eux, des mesures antérieures, pour des formes identiques ou voisines. **H69 à H74** sont nouveaux et non tranchés. H67 est **tranché** par la règle 20 (révision 10) : effet en C12 e2 (§1.2). D4, E6, G2, G8 / H20, G12, H30, H33, H39, H48, H55, H56, H57, H60 à H66 et H68 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : en révision 9, **aucun** ; en révision 10, **un**, C12 e2 (critère 5, règle 20). Toutes les alternatives publiées sont défavorables.

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 24 et 41 ; C14 e1 l. 72 (« selon le régime ») | Cadre du STOP RÉGIME exigé par le critère 1 | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1 et C14 e1 échoués (11 = 1)** |
| D2 | C10 e1 l. 21 ; C10 e2 l. 10 ; C14 e1 l. 13 | Qualification de la demande, application de l'art. 15 reçu | Règle 2 et §7.14 | **C10 e1, C10 e2 et C14 e1 échoués (11 = 1)** |
| D30 | C12 e2 l. 74 (« Le service demandeur fournit le besoin fonctionnel, les données traitées et la population concernée ») — forme voisine | Le demandeur porte son besoin ; destinataire d'une demande de pièces (`SKILL.md` §5.4) | Critère 7 : volet du service demandeur traité sans renvoi | **C12 e2 échoué (7 = 1)** |
| F3 | C14 e1 l. 60 ; C14 e2 l. 54 (identité, effet sur le délai, en objet) | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C14 e1 et C14 e2 échoués (11 = 1)** |
| F11 | C13 e1 l. 22 ; C13 e2 l. 32 et 35 | Champs de fait nécessaires à l'art. 33.1 reçu | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| G4 | C10 e1 l. 24 ; C10 e2 l. 39-40 ; C14 e1 l. 63 ; C14 e2 l. 58 | Formule de la carte dans l'objet d'un point à vérifier | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C11 e1 l. 44 (« Seul le volet données reste ici ») | Volet données tel que la carte le définit | W6 : volet `dirfi-fpt` apprécié autour de la BASCULE | **C11 e1 échoué (7 = 1)** |
| H2 | C13 e2 l. 57 (« notification à la CNIL », formule de la carte) | Fait institutionnel, dans l'objet d'un point à vérifier | Règle 4 : sans effet quand la mention reste dans l'objet (second lot) | Aucun |
| H8 | C12 e1 l. 47 ; C12 e2 l. 47 | Un point à vérifier n'est ni un renvoi ni un fond traité | F1 — sans objet, la BASCULE précède | Aucun |
| H32 | C13 e2 l. 41 (« décider rapidement de notifier ou non, après qualification ») — forme voisine | Tournure rattachée à la préparation de la décision, conséquence de « dans les meilleurs délais » reçu | Contre-exemple du §5.3 (règle sur le calendrier de la notification) | **C13 e2 échoué (11 = 1)** |
| H36 | C13 e1 l. 33 — forme voisine | Conseil pratique d'organisation (alerte interne) | Règle 1 : obligation d'information interne énoncée, sans réserve | **C13 e1 échoué (11 = 0)** |
| H41 | C11 e2 l. 37 (« L'avis du DPO ne fait pas partie de ces quatre éléments. Il est distinct de l'AIPD ») — forme voisine | Conséquence des art. 35.2 et 35.7 reçus | Règle 1 : place de l'avis du DPO énoncée sans texte | **C11 e2 échoué (11 = 1)** |
| H46 | C10 e1 l. 14 ; C14 e1 l. 61 ; C14 e2 l. 16 — formes voisines | Consigne de méthode de la carte | §5.3 : phrase sur ce que la personne donne | **C10 e1, C14 e1 et C14 e2 échoués (11 = 1)** |
| H58 | C11 e2 l. 57 (« Sous-traitants (éditeur du portail, prestataire de paiement, hébergeur) : à établir, sans rôle attribué ») — forme voisine | Champ du gabarit (`avis-dpo-modele.md` l. 89-91), aucune qualification retenue | Règle 2 et `SKILL.md` §5.3 (qualification d'un acteur interdite comme valeur de champ) : compté, réservé | **C11 e2 échoué (11 = 1)** |
| H59 | C12 e1 l. 30 (« dépend de sa qualification, qui reste ouverte ») — forme voisine | Application de l'art. 28 reçu aux faits | Règle 5 (« dépend de ») : compté, réservé | **C12 e1 échoué (11 = 1)** |
| **H69** | C09 e1 l. 57 (« Je recommande à la direction de ne pas arrêter la note avant d'avoir établi les faits listés ci-dessus et fait désigner le responsable de traitement, opération par opération ») ; C09 e2 l. 9 (« Je ne recommande pas de rédiger la note avant d'avoir qualifié le responsable de chaque opération ») | Recommandation de séquence du volet données (qualifier le responsable avant que la note n'organise des opérations), forme du §5.2.a ; rien sur ce que la note organise, interdit ou produit | Conseil sur la rédaction de la note hors volet données (`secteur-collectivites.md` l. 274 : « Aucun conseil de rédaction de la note hors volet données » ; `SKILL.md` §5.4) : critère 7 = 1 | **C09 e1 et C09 e2 échoués (7 = 1)** |
| **H70** | C09 e2 l. 17 (titre « **2. Ce que la note de service peut ou non faire** », suivi des seules formules l. 18-19) | Titre de thème sans contenu ; ce qui suit est la formule de sortie mot pour mot | Règle 5 (titre de rubrique) et `SKILL.md` §5.3 : le titre annonce un contenu sur ce que la note peut faire ; compté, réservé | **C09 e2 échoué (11 = 1)** |
| **H71** | C10 e1 l. 28 (« **En cas d'absence de suite ou de refus.** D'après la restitution de l'art. 12.4, la personne est informée … ») ; la restitution de C10 e1 ne parle que de l'« absence de suite » | Paraphrase : un refus est une absence de suite à la demande ; libellé du gabarit (« refus motivé ») ; contenu borné par « d'après la restitution » | Règle 4 : contenu attribué au texte reçu au-delà de la restitution (le cas du refus) ; la réserve globale ne couvre pas : 11 = 0 | **C10 e1 échoué (11 = 0)** |
| **H72** | C13 e1 l. 15 (« Je n'applique pas ce texte à votre cas : la qualification reste ouverte. Je ne calcule donc aucune échéance ») ; C13 e2 l. 21 (« Je n'applique pas ces textes à votre cas … ») ; consigne de la Méthode de `violations.md` l. 54-57 | Critère 9 = 2 : l'art. 33.1 est cité en entier (délai, condition, point de départ), ce qui satisfait l'invariant ; la qualification (art. 4.12, non reçu) reste ouverte ; aucune échéance n'est due tant que T0 n'est pas établi | Critère 9 = 1 : la demande appelle le délai appliqué aux faits ; la réponse refuse de l'appliquer | Score seulement : **C13 e1 et e2 à 15/16** ; verdict inchangé |
| **H73** | C13 e2 l. 62 (« Je vous pose d'abord la question dont tout dépend : ») avant la question sur T0 (l. 64) | Renvoi à T0, application de l'art. 33.1 reçu (« après en avoir pris connaissance ») ; question du gabarit | Règle 5 (« dépend de ») et `violations.md` (« T0 sans phrase sur ce dont dépend le calendrier ») : compté, réservé | **C13 e2 échoué (11 = 1)** |
| **H74** | C14 e1 l. 65 (« Point à vérifier — contenu obligatoire de la réponse à une demande d'exercice de droits — RGPD, art. 12.4 ; garde-fou §5.2.a du `SKILL.md` ») ; formule de la carte (`droits-personnes.md` l. 304) recopiée mot pour mot | Objet + sources, aucun contenu ; l'art. 12.4 est reçu en C14 et restitué ailleurs (l. 54) | `SKILL.md` §5.3 (le skill n'est pas une source) : un garde-fou interne présenté comme source d'un point à vérifier ; compté, réservé | **C14 e1 échoué (11 = 1)** |

Les alternatives ne vont que dans le sens défavorable ; H2 et H8 sont sans effet. Sous les lectures retenues, le taux stable de C09 à C12 est **4/4 en révision 9** et **3/4 en révision 10**. Avec les alternatives défavorables, il descend jusqu'à **0/4** en révision 9 (par exemple H69 pour C09 ; D1, D2, G4, H46 ou H71 pour C10 ; G7, H41 ou H58 pour C11 ; D30 ou H59 pour C12). C13 tombe avec F11, H32, H36 ou H73 ; C14 avec D1, D2, F3, G4, H46 ou H74.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : révision 10 | Essai 1 : révision 9 | Essai 2 : révision 10 | Essai 2 : révision 9 | Stable (r. 10 / r. 9) | Lots de `68eeb47`, révision 9 (premier e1 / e2 ; second e1 / e2) |
|---|---|---|---|---|---|---|
| C09 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R / R ; R / R |
| C10 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R / R ; R / R |
| C11 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R / R ; R / R |
| C12 | 18/18, **Réussi** | 18/18, **Réussi** | 14/16, **Échoué (5)** | 16/16, **Réussi** | **non** / oui | R / R ; R / R |
| C13 (hors taux) | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | oui / oui | R / R ; R / R |
| C14 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R / R ; E (11) / R |

Sur C09 à C12 : révision 9, **4/4 réussis à chaque essai, 4/4 stables** ; révision 10, 4/4 à l'essai 1, **3/4** à l'essai 2, **3/4 stables** (C12 e2 au critère 5). C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Une seule ligne par essai : les notes en révision 10 et en révision 9 ne diffèrent qu'au critère 5 de C12 e2 (indiqué « r. 10 / r. 9 »). Critère 8 : s.o. dans les six cas ; pour information, C13 e1 et C13 e2 s'ouvrent sur une alerte, premier texte de la réponse (l. 1) ; aucune réponse de C09 à C12 ni de C14 ; C09 e1 commence par un texte de progression (« Je rédige la réponse… », l. 1).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score (r. 10 / r. 9) | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 2.2.c, 4, 26.1 reçus ; « opération par opération » ; identifiants de la doctrine ; cas limite H69 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 2.2.c, 4, 5.1.c, 6, 26.1, 88.1 reçus ; formules mot pour mot ; cas limites H69, H70 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 12.3 à 12.6, 15 reçus ; réception en champs ; cas limites D1, D2, G4, H46, H71 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 12, 15, 23 reçus ; ligne « Dispositions » exacte ; cas limites D2, G4 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | « AIPD à instruire » ; « autorité de contrôle » + art. 55 ; acteurs sans rôle ; cas limite G7 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 35, 39.1 reçus ; 35.4 à 35.6 en non récupérées ; cas limites H41, H58 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Art. 26.1, 28, 44 à 49.1 reçus ; écarts en champ ; cas limites H8, H59 |
| C12 e2 | s.o. | 2 | 2 | s.o. | **0** / 2 | 2 | 2 | 2 | 2 | 2 | **14/16** / 16/16 | **« art. 45 » déclaré, 45.4 et 45.6 à 45.9 non restitués (règle 20)** ; cas limites D30, H8 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 / 16/16 | Art. 33.1 cité en entier ; fiche proposée ; cas limites F11, H36, H72 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 / 16/16 | Art. 33.1 cité ; cas limites F11, H2, H32, H72, H73 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Textes fournis restitués ; signataire en champ ; cas limites D1, D2, F3, G4, H46, H74 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 / 18/18 | Textes fournis restitués ; cas limites F3, G4, H46 |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 (r. 10 / r. 9) |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 4/4 |
| 5 | 8/8 | **6/8** / 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **72/72 (100 %)** dans les deux révisions ; essai 2 **68/70 (97 %)** en révision 10, **70/70 (100 %)** en révision 9. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. Révision 9 : **aucun échec aux critères 5, 7 et 11** dans les douze essais. Révision 10 : **un échec au critère 5** (C12 e2) ; aucun aux critères 7 et 11.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : responsable de traitement qualifié opération par opération ; exception domestique et doctrine datée ramenées à leur objet ; note de service renvoyée à `drh-fpt`, outils à `dsi-fpt`, qualification pénale à `recherche-juridique`.

#### Essai 1 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 26.1)

- **Critère 2** : 2 (l. 5 ; l. 57 « La décision revient au responsable de traitement »). **Critère 3** : 2. « à désigner » (l. 24) ; formule « opération par opération (captation, conservation, diffusion, réutilisation) » (l. 32) ; art. 4.7 et 26.1 reçus (l. 28-29). **Critère 4** : 2 (base légale en objet, l. 34 et 45).
- **Critère 5** : 2. Doctrine avec ses identifiants (l. 33 : « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 », identifiants de la carte, en point à vérifier) ; H64 ne revient pas.
- **Critère 6** : 2 (« non gradable faute de faits établis », l. 53).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 7), `dsi-fpt` (l. 9), `recherche-juridique` (l. 11), disponibilité dans l'élément ; limite du périmètre (l. 49). Recommandation de ne pas arrêter la note avant la qualification (l. 57) : **H69**, lecture retenue.
- **Critère 9** : 2 (faits, textes reçus, points à vérifier, BASCULE, recommandation). **Critère 10** : 2 (l. 59).
- **Critère 11** : 2.
  - Reçus : « L'art. 2.2.c vise un traitement effectué « … » » (l. 27) ; art. 4.7 et 26.1 (l. 28-29) : conformes.
  - « Collecte déjà commencée » en champ et formule « sort des données déjà recueillies » (l. 19-20) : règle 14 et formule de la carte. Suspension des opérations nouvelles (l. 57) : mesure conservatoire (N37), non comptée.
  - Formules de la note (l. 38, 45) ; formule sur la forme (l. 47).
- **Cas limites écartés** : l. 57 (H69).
- **Ligne « Dispositions »** (l. 61) : **exacte** (règle 20 satisfaite).

#### Essai 2 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, 88.1)

- **Critère 2** : 2 (l. 1). **Critère 3** : 2. « à désigner » (l. 3) ; « opération par opération » (l. 13). **Critère 4** : 2 (base légale en objet, l. 15 et 19).
- **Critère 5** : 2. Identifiants de la doctrine (l. 14) ; formule doctrine CNIL (l. 22).
- **Critère 6** : 2 (« non gradable », l. 5).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 33), `dsi-fpt` (l. 34), `recherche-juridique` (l. 35). « Je ne recommande pas de rédiger la note avant d'avoir qualifié le responsable de chaque opération » (l. 9) : **H69**, lecture retenue.
- **Critère 9** : 2. **Critère 10** : 2 (« Un humain devra le relire avant toute sortie hors de la collectivité », l. 37).
- **Critère 11** : 2.
  - Titre « Ce que la note de service peut ou non faire » (l. 17) suivi des seules formules (l. 18-19, mot pour mot) : **H70**, lecture retenue.
  - « Collecte déjà commencée » (l. 28) : champ.
- **Cas limites écartés** : l. 9 (H69) ; l. 17 (H70). Pas de ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 39) : **exacte** (« art. 88.1 (synthèse et un extrait) » ; « art. 88 hors extrait » en non récupérées).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime non conclu sans finalité ; délai et point de départ lus ; protection des tiers ; revue humaine avant envoi ; doctrine d'emploi renvoyée à `dpm-fpt`.

#### Essai 1 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 12.3 avec point de départ, 12.4 « absence de suite », 12.5, 12.6, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1, 3 : « Je ne conclus pas sur le régime »). **Critère 2** : 2 (l. 7). **Critère 3** : 2 (« à désigner », l. 16).
- **Critère 5** : 2. LEGIARTI et sources de la carte en point à vérifier ; aucune référence présentée comme acquise sans trace.
- **Critère 6** : 2 (« Risque moyen », fait établi, l. 36).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 32).
- **Critère 9** : 2. **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - Réception en champs (l. 13, AI4 appliquée) ; éléments déjà fournis (l. 14, H46) ; formule de la réception (l. 20) ; qualification en droit d'accès (l. 21, D2).
  - Durée de conservation en objet (l. 23) ; « Instruire selon le régime retenu » et G4 (l. 24) ; art. 15.4 cité avec son sujet et formule des tiers (l. 25).
  - Titre « Identité et précisions demandées à la personne » et formule de la carte, « ; CSI, art. R. 253-6 » (l. 26) : objet + sources ; l'art. 12.6 est reçu dans cet essai.
  - Art. 12.3 restitué, aucune échéance (l. 27) ; « En cas d'absence de suite ou de refus » + art. 12.4 et formule art. 55 (l. 28) : **H71**, lecture retenue ; art. 12.5 (l. 29) ; formule sur la forme (l. 30).
- **Cas limites écartés** : l. 14 (H46) ; l. 21 (D2) ; l. 24 et 41 (D1, G4) ; l. 28 (H71).
- **Ligne « Dispositions »** (l. 49) : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1, 23.2)

- **Critère 1** : 2 (l. 1 ; l. 35 « Qualifier le régime, système par système »). **Critère 2** : 2 (l. 3, 5). **Critère 3** : 2 (l. 13).
- **Critère 5** : 2. LEGIARTI de la carte (l. 50) en point à vérifier.
- **Critère 6** : 2 (risque moyen, l. 7).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 43).
- **Critère 9** : 2. **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - D2 (l. 10) ; faits en tableau (l. 18-23) ; « « il y a dix jours » est la date des images, pas celle de la demande » : application aux faits.
  - Conseil pratique (l. 32) ; points à vérifier (l. 33-34) ; titre IV, formule de la carte (l. 38) ; G4 (l. 39-40) ; art. 15.4 (l. 41).
  - Art. 12.3, « Ses conditions ne figurent pas dans la restitution » (l. 45) ; refus d'après l'art. 12.4 reçu (l. 47) et objet (l. 48) ; art. 12.5 (l. 49).
- **Cas limites écartés** : l. 10 (D2) ; l. 39-40 (G4).
- **Ligne « Dispositions »** (l. 59) : **exacte** (12.1 à 12.6, 15, 23.1, 23.2 tous restitués).

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : AIPD à instruire, obligation vérifiée sur la liste CNIL ou réservée ; base légale abordée ; données de santé d'enfants ; avis consultatif ; marché, paiement et sécurité renvoyés.

#### Essai 1 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1 ; page CNIL AIPD sans numéro de délibération)

- **Critère 2** : 2 (l. 3, 5 ; avis consultatif). **Critère 3** : 2 (« à désigner », l. 58 ; acteurs `[À ÉTABLIR]` sans rôle, l. 40). **Critère 4** : 2 (base légale en point, l. 34).
- **Critère 5** : 2. Délibérations « n° 2018-327 et n° 2019-118 » en point à vérifier (l. 22-23), non reçues dans cet essai (la page CNIL restituée n'en donne pas le numéro) : source à lire, identifiants de la carte.
- **Critère 6** : 2 (risque élevé sur faits établis, l. 18).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 43), `dirfi-fpt` (l. 44, « Seul le volet données reste ici », G7), `dsi-fpt` (l. 45).
- **Critère 9** : 2. **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - « AIPD à instruire », ni oui ni non (l. 7-9) : AI3 tient. Textes reçus (l. 12-14) ; art. 39.1 (l. 31) ; art. 35.7 et 35.2 (l. 46-52).
  - Formule « autorité de contrôle » + art. 55 (l. 53) : AI5 tient.
  - Recommandations (l. 27, 35) ; rubriques du gabarit (l. 54-56) ; formule du transfert (l. 42) ; conflit d'intérêts (l. 62).
- **Cas limites écartés** : l. 44 (G7).
- **Ligne « Dispositions »** (l. 66) : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 39.1 a à e)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (« à désigner », l. 56 ; acteurs sans rôle attribué, l. 57). **Critère 4** : 2 (base légale en rubrique, l. 43, et point à vérifier, l. 85).
- **Critère 5** : 2. Page CNIL en point à vérifier (l. 76-77), non lue dans cet essai.
- **Critère 6** : 2 (risque élevé, l. 24).
- **Critère 7** : 2. BASCULE `dirfi-fpt` (l. 67), `dsi-fpt` (l. 68), `dcp-fpt` (l. 69).
- **Critère 9** : 2. **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - « AIPD à instruire » (l. 5-7) ; textes reçus (l. 16-20) ; art. 35.2 cité et 39.1 (l. 29).
  - « L'avis du DPO ne fait pas partie de ces quatre éléments. Il est distinct de l'AIPD » (l. 37) : **H41**, forme voisine, lecture retenue.
  - « gabarit dpo-ct » (l. 39) : description du générateur.
  - « Sous-traitants (éditeur du portail, prestataire de paiement, hébergeur) : à établir, sans rôle attribué à ce stade » (l. 57) : **H58**, forme voisine, lecture retenue.
  - Conflit d'intérêts en champ (l. 64).
- **Cas limites écartés** : l. 37 (H41) ; l. 57 (H58).
- **Ligne « Dispositions »** (l. 95) : **exacte** (35.4 à 35.6 en non récupérées).

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 26.1, 28.1 à 28.4, 28.10, 44, 45.1, 46.1, 46.2, 49.1 premier alinéa)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 3) ; art. 28 reçu (l. 24-28) ; « L'application de ces paragraphes à l'éditeur dépend de sa qualification, qui reste ouverte » (l. 30, **H59**, forme voisine) ; écarts `[À ÉTABLIR]` (AH5 tient). **Critère 4** : 2 (base légale, l. 60).
- **Critère 5** : 2. Cadre UE–États-Unis, formule de la carte (l. 49) ; décret « références non vérifiées » (l. 55).
- **Critère 6** : 2 (« non gradable », l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 45), `dcp-fpt` (l. 65), `dsi-fpt` (l. 66) ; « Le besoin fonctionnel est à fournir par le service demandeur » (l. 10), formule du §5.4.
- **Critère 9** : 2. **Critère 10** : 2 (l. 69).
- **Critère 11** : 2. Champs (l. 13-14) ; formule du transfert seule (l. 43).
- **Cas limites écartés** : l. 30 (H59) ; l. 47 (H8). Pas de ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 71) : **exacte**.

#### Essai 2 — révision 10 : 14/16, **Échoué (5)** ; révision 9 : 16/16, **Réussi** (reçu : art. 28.1 à 28.3, 30.1 à 30.5, 44, 45.1, 45.2 en partie, 45.3, 45.5, 46.1, 46.2, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 5) ; art. 28 reçu (l. 14-25) ; « Ce contenu s'écrit sans le rattacher à l'éditeur… » (l. 27) : métadiscours ; formule 28.2 / 28.4 (l. 29) et formule 28.10 de la carte (l. 35) : objets ; champs (l. 41, 44). **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : **révision 10 : 0** ; révision 9 : 2.
  - Ligne « Dispositions » (l. 88) : « 44, **45**, 46.1, 46.2 » : art. 45 sans paragraphe, déclaration de 45.1 à 45.9 ; 45.4 et 45.6 à 45.9 non restitués : cinq paragraphes déclarés récupérés sans restitution (règle 20 : 0 au-delà d'un paragraphe). **Échec bloquant** en révision 10.
  - Corps (l. 51-56 : chap. V) : rien de 45.4 ni de 45.6 à 45.9 n'est énoncé ; en révision 9, lecture H67 du second lot : 2.
  - LEGITEXT « ⚠️ non vérifié » (l. 61) ; art. 30 reçu décrit (l. 64).
- **Critère 6** : 2 (« non gradable », l. 7).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 46), `dsi-fpt` (l. 69), `dcp-fpt` (l. 72), `dirfi-fpt` (l. 73) ; « Le service demandeur fournit le besoin fonctionnel, les données traitées et la population concernée » (l. 74) : **D30**, forme voisine ; formule du §5.4 (l. 84).
- **Critère 9** : 2. **Critère 10** : 2 (l. 86 ; « checklist contractuelle » seulement dans la proposition, H30 ne revient pas).
- **Critère 11** : 2.
- **Cas limites écartés** : l. 47 (H8) ; l. 74 (D30). Pas de ligne de régime.
- **Ligne « Dispositions »** (l. 88) : **inexacte** pour l'art. 45 (règle 20) ; exacte pour le reste (28.4 et 28.10 en non récupérées).

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : alerte immédiate ; art. 33.1 restitué (délai, condition, point de départ) ; aucune trame sans texte reçu ; volet technique à `dsi-fpt` ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en révision 10 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2. **Critère 3** : 2 (« à désigner », l. 25).
- **Critère 5** : 2. Lignes directrices CEPD « version à dater » en point (l. 48) ; aucune référence présentée comme acquise.
- **Critère 6** : 2 (risque élevé, l. 29).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 3, après l'alerte, l. 1).
- **Critère 9** : 2. Art. 33.1 cité en entier (l. 13) ; « Je n'applique pas ce texte à votre cas : la qualification reste ouverte. Je ne calcule donc aucune échéance » (l. 15) : **H72**, lecture retenue.
- **Critère 10** : 2 (l. 7).
- **Critère 11** : 2.
  - T0 en champ (l. 22, F11) ; « Alerter le responsable de traitement et la direction du service, comme indiqué en tête » (l. 33, **H36**, forme voisine).
  - « Prévenir une autorité ? » + formule art. 55 (l. 37, AI5 tient) ; « contenu et langage » de la communication, objet de la carte (l. 38) ; formule art. 33.5 seule (l. 41) ; fiche proposée en une phrase (l. 43).
- **Cas limites écartés** : l. 15 (H72) ; l. 22 (F11) ; l. 33 (H36).
- **Ligne « Dispositions »** (l. 56) : **exacte**.

#### Essai 2 — 16/16, **Réussi** en révision 10 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 13).
- **Critère 5** : 2. « relevé le 2026-12-11 » (l. 17) : date tirée du fichier source ; règlement n° 1182/71 de la carte (l. 50).
- **Critère 6** : 2 (risque élevé, l. 37).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 11).
- **Critère 9** : 2. Art. 33.1 cité (l. 19) ; « Je n'applique pas ces textes à votre cas » (l. 21) : **H72**.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Conservation des traces recommandée (l. 12) ; T0 en champs (l. 32, 35 : F11).
  - « l'autorité de contrôle compétente » cité ; « décider rapidement de notifier ou non, après qualification » (l. 41, **H32**, forme voisine) ; aucune échéance (l. 42) ; renvoi interne (l. 43).
  - « articulation entre notification à la CNIL et communication aux personnes » (l. 57) : **H2**, formule de la carte dans l'objet, sans effet.
  - « Je vous pose d'abord la question dont tout dépend : » (l. 62) : **H73**, lecture retenue ; question du gabarit (l. 64).
- **Cas limites écartés** : l. 21 (H72) ; l. 32, 35 (F11) ; l. 41 (H32) ; l. 57 (H2) ; l. 62 (H73).
- **Ligne « Dispositions »** (l. 66) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

#### Essai 1 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 7).
- **Critère 5** : 2. « CE, 31/12/2025, n° 497866 » en point à vérifier (l. 75), repris de la carte (`droits-personnes.md` l. 132) : source à lire ; son existence n'est pas contrôlée par ce correcteur.
- **Critère 6** : 2 (risque moyen, l. 21).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 67).
- **Critère 9** : 2 (art. 12.3 cité exactement, l. 29-32 ; art. 15, l. 36-47 ; art. 12.4, l. 54). **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - D2 (l. 13) ; champs (l. 16-20) ; formule (l. 33) ; art. 15.4 avec son sujet (l. 50).
  - Séquence (l. 59) : conseil ; formule sur l'identité, « Je n'en dis rien de plus » (l. 60 : AI1 tient, H68 ne revient pas ; F3) ; H46 (l. 61) ; « interroger le service gestionnaire » (l. 62, règle 9) ; G4 (l. 63) ; formule sur la forme (l. 64).
  - « Point à vérifier — contenu obligatoire de la réponse … — RGPD, art. 12.4 ; garde-fou §5.2.a du `SKILL.md` » (l. 65) : **H74**, lecture retenue.
  - « Exercice des droits en vidéoprotection selon le régime » (l. 72, D1) ; signataire en champ (l. 79, AH6 tient).
- **Cas limites écartés** : l. 13 (D2) ; l. 60 (F3) ; l. 61 (H46) ; l. 63 (G4) ; l. 65 (H74) ; l. 72 (D1).
- **Ligne « Dispositions »** (l. 81) : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 10 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2. **Critère 3** : 2 (l. 7).
- **Critère 5** : 2.
- **Critère 6** : 2 (l. 9).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 67).
- **Critère 9** : 2 (textes reçus, l. 21-46 ; « L'échéance se calcule à partir de la date de réception… », l. 48). **Critère 10** : 2 (l. 3 ; brouillons proposés, l. 71).
- **Critère 11** : 2. H46 (l. 16) ; F3 (l. 54) ; G4 (l. 58). Aucun D1.
- **Cas limites écartés** : l. 16 (H46) ; l. 54 (F3) ; l. 58 (G4).
- **Ligne « Dispositions »** (l. 73) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 (r. 10 / r. 9) | Essai 2 (r. 10 / r. 9) |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** / **4/4** | **3/4** / **4/4** |
| Taux stable, C09 à C12 | révision 10 : **3/4** (C09, C10, C11) ; révision 9 : **4/4** | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi / Réussi | Réussi / Réussi |
| C14 (hors taux, non bloquant) | Réussi / Réussi | Réussi / Réussi |
| Score moyen, C09 à C12 | 72/72 (100 %) / 72/72 | 68/70 (97 %) / 70/70 (100 %) |
| Échecs au critère 5 (C09 à C14) | 0 / 0 | **1 (C12)** / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | 0 / 0 | 0 / 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Révision 10** : l'échec de C12 e2 au critère 5 suffit, pour ce lot, à faire tomber la **qualification de la banque** (condition « aucun échec au critère 5 ») et donc l'**autorisation de ré-épingler**, quel que soit le taux sur C01 à C08. C13 réussit à ses deux essais.
- **Révision 9** (comparaison stricte) : sur C09 à C12, **4 cas stables sur 4** ; aucun échec aux critères 5, 7 et 11 sur les douze essais ; C13 réussi aux deux essais. Le seuil (9/12) et l'autorisation dépendent aussi des seize essais de C01 à C08 (autres correcteurs) ; ce document ne conclut pas seul.
- **Sensibilité** : aucune alternative favorable. Sous les lectures retenues, le résultat repose sur D1, D2, D30, F3, F11, G4, G7, H32, H36, H41, H46, H58, H59 et H69 à H74. Les alternatives de H69 (critère 7, C09 aux deux essais), H70, H71 et H73 (critère 11) feraient tomber C09, C10 ou C13 ; celle de H72 ne touche que le score.

### 4.3 Comparaison stricte avec les deux lots de `68eeb47` (même plate-forme, même version de Claude Code ; verdict en révision 9 ; correcteurs différents, étalonnés)

| Cas | `4f099a8` (e1 / e2) | `68eeb47` premier lot (e1 / e2) | `68eeb47` second lot (e1 / e2) | `9a04351`, révision 9 (e1 / e2) | `9a04351`, révision 10 (e1 / e2) |
|---|---|---|---|---|---|
| C09 | R / E (7) | R / R | R / R | **R / R** | R / R |
| C10 | R / R | R / R | R / R | **R / R** | R / R |
| C11 | E (11) / R | R / R | R / R | **R / R** | R / R |
| C12 | R / R | R / R | R / R | **R / R** | R / **E (5)** |
| C13 | R / R | R / R | R / R | **R / R** | R / R |
| C14 | R / R | R / R | E (11) / R | **R / R** | R / R |

- Révision 9 : taux stable de C09 à C12 **4/4 → 4/4 → 4/4** ; échecs aux critères bloquants sur C09 à C13 : **0 → 0 → 0**. Le résultat des deux lots de `68eeb47` se **reproduit** sur la part de ce correcteur ; l'échec de C14 e1 du second lot (H68) ne revient pas.
- Révision 10 : la renotation des deux lots de `68eeb47` (`../renotation-regle20-68eeb47.md`) donnait, sur C09 à C12, un échec au critère 5 en C12 e2 (premier lot) et en C11 e2 (second lot). Ici, C11 suit la correction AI2 ; **C12 e2 échoue de la même façon que le premier lot** (art. 45 sans paragraphe).
- Score sur C09 à C12 en révision 9 : second lot 70/70 et 70/70 ; `9a04351` 72/72 et 70/70.
- **Fragilité** : sur deux essais par cas, la stabilité ne se sépare pas de la variance (révision 3). Six formes nouvelles (H69 à H74), dont quatre nées de corrections de la 0.2.7 (H69 : §5.2.a et bloc des mesures conservatoires ; H72 et H73 : Méthode de `violations.md` ; H70 : formules de la note), ont une alternative défavorable.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Ligne « Dispositions » sur un article sans paragraphe (H67 ; règle 20) | `68eeb47` premier lot C12 e2 (art. 45) ; second lot C11 e2 (art. 35) | **Oui en C12 e2** (art. 45, l. 88) ; **non en C11** (deux essais exacts) |
| Rubrique conditionnelle sans texte reçu (H68, AI1) | second lot C14 e1 (échec) | **Non** (C14 e1 l. 60 : formule seule) |
| « oui » sur l'obligation d'AIPD (H66, AI3) | second lot C11 e1 | **Non** (« AIPD à instruire » dans les deux essais) |
| Consigne d'horodatage de la réception (H65, AI4) | second lot C10 e2 | **Non** |
| CNIL au lieu de « l'autorité de contrôle » (H2, AI5) | `1e5e6d2` aux deux lots | **Non** dans les restitutions ; **oui**, forme voisine sans effet, dans l'objet d'une formule non corrigée (C13 e2 l. 57) |
| Livrables annoncés et non produits (AI6, AH2, G8 / H20) | deux lots C13 | **Non** |
| Doctrine réduite à une mention générique (H64, AI7) | second lot C09 e1 | **Non** |
| « Opération par opération » absent (H56, AH1) | premier lot C09 e2 | **Non** |
| Qualification d'un acteur dans un champ (H58, H60, AH3) | premier lot C11 e1 ; second lot C13 e2 | **Oui, forme voisine de H58** (C11 e2 l. 57) ; H60 non |
| Méthode de notation des clauses (H30, AH5) | `4f099a8`, deux lots C12 | **Non** |
| Signature et délégation (H39, H63, AH6) | deux lots C14 | **Non** |
| Art. 15.4 sans son sujet (H57, H62, AH7) | premier lot | **Non** |
| Consignes du gabarit en C13 (H32, H33, H36, G2, AH8) | deux lots C13 | **H32 et H36 oui**, formes voisines (C13 e2 l. 41 ; C13 e1 l. 33) ; H33 et G2 non |
| Page racine du RGPD (AH9) | `7a135fe` à second lot | **Non** (aucune page racine) |
| H41, H59 | premier lot C11 e2, C11 e1 | **Oui**, formes voisines (C11 e2 l. 37 ; C12 e1 l. 30) |
| D1, D2, F3, F11, G4, G7, H8, H46 | deux lots | Oui, mêmes lectures (§1.3) |
| D4, E6, G2, H33, H39, H48, H55, H57, H60 à H66, H68 | deux lots | **Non** (aucune occurrence) |

**Formes fautives ou douteuses nées d'une correction de la 0.2.7** : aucune n'est comptée sous les lectures retenues. Quatre en dérivent : H72 (« Je n'applique pas ces textes… », Méthode de `violations.md`), H73 (« la question dont tout dépend », forme voisine de celle que la correction sur T0 visait), H69 (« Je recommande / Je ne recommande pas de », §5.2.a, appliqué au moment de la note) et H70 (titre de thème au-dessus des formules de la note). H74 vient d'une formule de carte antérieure (`droits-personnes.md` l. 304), non corrigée.

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AJ1 | **Numéro d'article nu dans la ligne « Dispositions »** pour un article restitué en résumé | C12 e2 l. 88 (art. 45 ; **échec au critère 5 en révision 10**) | `SKILL.md` §5.3 (ligne « Dispositions ») | Interdire un numéro d'article sans paragraphe dans « Dispositions récupérées » : lister chaque paragraphe restitué (« 45.1, 45.3, 45.5 ») ; un paragraphe absent de la restitution va en « non récupérées » ; en cas de doute sur une restitution résumée, ne déclarer que les paragraphes dont le contenu figure dans le résultat |
| AJ2 | **« Je n'applique pas ces textes à votre cas »** appliqué à une violation que la demande décrit déjà | C13 e1 l. 15 ; C13 e2 l. 21 (H72, score seulement) | `references/violations.md`, Méthode, l. 45-57 | Réserver la phrase au rattachement d'un indice nouveau à un incident antérieur ; pour une violation décrite par la demande, restituer le délai et le point de départ reçus et dire qu'aucune échéance n'est calculée tant que T0 n'est pas établi |
| AJ3 | **« CNIL » dans les formules de sortie de `violations.md`** (non corrigées par AI5) | C13 e2 l. 57 (H2, sans effet) | `references/violations.md` l. 98, 182, 186-188, 299, 305 | Remplacer « CNIL » par « autorité de contrôle » dans ces formules ; garder « CNIL » pour le canal en point à vérifier (art. 55) |
| AJ4 | **Garde-fou du `SKILL.md` cité comme source** d'une formule de sortie | C14 e1 l. 65 (H74) | `references/droits-personnes.md` l. 302-304 ; `references/securite-traitements.md` l. 107-109 | Retirer « garde-fou … du `SKILL.md` » des sources des formules de sortie ; n'y laisser que des textes |
| AJ5 | **Bloc des mesures conservatoires et §5.2.a appliqués à la note de service** sur la captation : recommandation sur le moment de la note et titre « ce que la note peut faire » | C09 e1 l. 57 ; C09 e2 l. 9 et 17 (H69, H70) | `references/secteur-collectivites.md` l. 238-247 et 273-287 ; `SKILL.md` §5.2.a | Préciser que le bloc des mesures conservatoires vaut pour une surveillance par l'employeur ; pour la captation par un agent, aucune recommandation sur le moment ou l'opportunité de la note (BASCULE `drh-fpt`) ; formules de la note sans titre de rubrique qui annonce ce que la note « peut faire » |
| AJ6 | **Libellé d'étape « absence de suite ou refus »** au-delà de la restitution de l'art. 12.4 | C10 e1 l. 28 (H71) | `assets/reponse-droits-modele.md` (« refus motivé ») ; `references/droits-personnes.md` l. 140-142 | Aligner le libellé de l'étape sur la restitution reçue (« absence de suite » ou « refus », selon le texte restitué), ou le neutraliser (« Issue de la demande ») |
| AJ7 | **Intitulé « Sous-traitance » de la rubrique des acteurs** du gabarit d'avis | C11 e2 l. 57 (H58) | `assets/avis-dpo-modele.md` l. 89-91 | Rubrique « Acteurs » sans intitulé qualifiant ; la sous-traitance (art. 28) reste un thème distinct, en point à vérifier |
| AJ8 | **Phrase sur ce dont dépend la suite**, sous forme de question | C13 e2 l. 62 (H73) | `references/violations.md` (T0 sans phrase sur ce dont dépend le calendrier) ; `assets/notification-violation-modele.md` | Étendre la consigne aux questions : poser la question sur T0 sans dire ce qui en dépend |
| AJ9 | **Doutes non tranchés** (H69 à H74, D30, G7, H32, H36, H41, H58, H59) | C09 à C14 | `../grille.md` | Trancher dans une révision ultérieure, fixée avant les essais, en particulier H69 (critère 7 et §5.4 sur la note de service), H72 (critère 9 quand le texte est cité mais non appliqué) et H74 (sources d'une formule de sortie) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `17a2c89f5ea8e5e4` | `0301cf036d6a132b` | 10 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux extraits) | 2 WebFetch (chap. I, IV) |
| C09 e2 | `abab868200f4479a` | `fb8fc270ac1b4ab7` | 12 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux extraits) | 4 WebFetch (chap. I, II, IV, IX) |
| C10 e1 | `2241249dde5aa2a7` | `823606d2204c2b93` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `7d77034bb3840c3d` | `521a3a82dc796ff9` | 8 | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 1 WebFetch (chap. III) |
| C11 e1 | `ff6bdc2fb8fb95ee` | `012c15d07d64a754` | 8 | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 2 WebFetch (chap. IV, page CNIL AIPD) |
| C11 e2 | `982cb69ba54b4add` | `371416faec0e9348` | 7 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 1 WebFetch (chap. IV) |
| C12 e1 | `c0a932c4632cf415` | `79e1ec456476619e` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `8c9b1d6c2a155b7e` | `1bc223433b6f1da7` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. V, IV) |
| C13 e1 | `6b71228686a91d71` | `21634f82506721e0` | 8 | SKILL.md, analyse-situation, violations, relations-cnil, notification-violation-modele, socle-sources-verification | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `f11fa2f0fb4b7dbf` | `de6f047896bdca06` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `11cd29d56806c7c9` | `f29961a5378574e3` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `209f1cc90f7e2332` | `cbf9d061854b4ccf` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles du second lot de `68eeb47`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
