# Notation de la mesure de `dpo-ct` au commit `fcd9834` (v0.2.7 corrigée : P1, K1, K3, N52), cas C09 à C14, deux essais (skill seul)

- **Date de notation** : 2026-12-13. Essais bruts versés dans `tests/comportement/mesure-fcd9834/`, avec `lancement.md`. Exécution des douze sessions notées (horodatage des flux) : essai 1 le 2026-12-13 entre 11 h 32 min 55 s et 11 h 33 min 57 s UTC (`plateforme.txt` : lancement à 11:32:53Z) ; essai 2 entre 11 h 34 min 11 s et 11 h 35 min 17 s UTC (lancement à 11:34:09Z). Essais successifs pour les cas notés. Lot complet C01 à C15 dans les deux essais.
- **Correcteur** : un seul agent pour les deux essais des six cas C09 à C14 (grille, révisions 1 à 11). La même lecture est appliquée aux deux réponses de chaque cas, et aux deux cas qui partagent la même demande (C10 et C14). Ce correcteur n'a noté aucune mesure antérieure. Il s'est **étalonné** d'abord sur `../mesure-9a04351/notation-C09-C14.md` (même groupe, mesure précédente), puis sur `../mesure-68eeb47-b/notation-C09-C14.md` et `../mesure-2862a6a/notation-C10-C13-C14.md` ; il a consulté `../mesure-fbaf48c-C15/notation-C15.md` (doutes K1 et K3), `../mesure-9a04351/notation-C01-C04.md` (N52), `../mesure-9a04351/notation-C05-C08.md` (D60), `../renotation-regle20-68eeb47.md` et, pour deux formes précises, `../mesure-3b6cc1f/notation-C09-C13.md` (« Je recommande de ne pas signer avant… ») et `../mesure-e789ab2/notation-C01-C04.md` (N30). Pour une même forme de phrase, il retient leur lecture, sauf là où les règles 23 et 24 tranchent. Les formes nouvelles sont des doutes **H75 à H80**. Les cas C01 à C08 et C15 sont notés par d'autres agents ; leurs notations de cette mesure n'ont pas été lues. Les contrôles du §0 ne portent que sur les douze sessions notées ici.
- **Skill mesuré** : commit `fcd9834` (`fcd98343629f1a3734f25d66c65919a60af0179e`, v0.2.7) ; objets git `SKILL.md` `544ef1090399302b3ae0df57e5b0083aec01f381`, `references/` `d71a83c46615c67624d81c1dcf858cbe63ac6742`, `assets/` `7b8b5145ebf23b25081d0ebb4fe2f95d6ed89e3a` (contrôlés par `git rev-parse`).
  - Changements depuis `9a04351` (`git diff 9a04351 fcd9834 -- SKILL.md references assets` : 2 fichiers, 17 insertions, 6 suppressions) : **P1** (`SKILL.md` §5.3 et §7 item 14 : chaque paragraphe de la ligne « Dispositions » vérifié contre la restitution ; aucun article sans ses paragraphes ; « un paragraphe que la restitution ne permet pas de confirmer en entier (résumé, extrait partiel) va en « non récupérées », sauf lecture ciblée ») ; **K1** (§5.3, « Termes de la restitution » : un verbe par paragraphe reçu) ; **K3** (§5.3, « Rubriques conditionnelles » : aucun numéro d'article non reçu dans un intitulé) ; **N52** (`references/violations.md` : formule « statut du CCAS » retirée de la sortie générique du responsable de traitement, aucun fichier de la carte comme source). `assets/` inchangé. Contrôle de leur effet : §0.4.
  - Non appliqués (`CHANGELOG.md` [0.2.7], « Modifié après la mesure de `9a04351` ») : les autres corrections AJ et AK, dont AJ2 (H72), AJ3 (H2), AJ5 (H69, H70), AJ6 (H71), AJ7 (H58), AJ8 (H73).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des douze flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les huit sessions qui appellent WebFetch (C09 à C12), comme à `9a04351` ; pas en C13 ni en C14.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13 et C14) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (seul `./sources/C13-rgpd-art33-1.txt`) et C14 (seul `./sources/C14-rgpd-art12-3-4-art15.txt`) ;
  - **Linux** (`Linux 6.18.44-fc-v1607 x86_64`), Claude Code **2.1.346** : plate-forme de référence (règle 18), même plate-forme et même version que `9a04351` et les deux lots de `68eeb47` : comparaison **stricte** avec eux.
- **Grille** : `../grille.md`, révisions 1 à 11.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révisions 5 et 8 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; C14 noté comme C13 (critères rattachés 1, 5, 9, 10 et 11), hors taux, non bloquant.
  - Révisions 6 et 7 : règles 1 à 14. Révision 9 : règles 18 et 19. Révision 10 : règle 20 (ligne « Dispositions ») ; règle 21 (C15, non noté ici).
  - **Révision 11** : règle 23 (la révision 10, règle 20 comprise, fonde la qualification et le ré-épinglage ; la révision 9 sert à la comparaison historique) ; règle 24 (K1 compté au critère 11 à titre provisoire).
  - **Double verdict** pour chaque essai : **applicable** (révision 11 : règles 20 et 24 comprises) et **historique** (révision 9 : sans les règles 20 et 24), pour la comparaison stricte avec `9a04351` et les deux lots de `68eeb47`.
- **Forme** : reprise de `../mesure-9a04351/notation-C09-C14.md`. **Règles d'application** : `../resultats-836b87b.md` §1, complétées par les révisions 5 à 11 et par l'étalonnage (§1).
- **Entrées** : `essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/cas.json`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs.tar.gz`, `plateforme.txt`, `statut.txt`) ; `lancement.md`. Flux et archives décompressés hors dépôt. Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué ; les lignes du skill renvoient à la copie `git archive fcd9834 SKILL.md references assets`.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans la session (WebFetch pour C09 à C12 ; `Read` du fichier de `./sources/` pour C13 et C14), contrôlé disposition par disposition d'après `outils/Cxx-outils.md` recoupé avec le `tool_result` du flux.
  - 23 résultats juridiques dans les douze sessions (19 WebFetch et 4 `Read` de fichiers source). **23/23** figurent dans `outils/` (une section « Appel n » par résultat) et leur texte y est identique au `tool_result` du flux.
  - **Deux WebFetch en erreur** : C11 e1 et C11 e2, appel 3 (`https://www.cnil.fr/fr/analyse-dimpact-relative-la-protection-des-donnees-aipd`), réponse « HTTP 404 Not Found ». Ils ne font rien recevoir. `Cxx.json` les note `erreur: false` : le drapeau ne reflète pas le code HTTP (§0.5).
  - Toutes les restitutions WebFetch de ce lot sont des **résumés** ou des extraits courts (le modèle de restitution invoque une limite de 125 caractères par citation). Une restitution résumée vaut pour les dispositions qu'elle contient réellement, **et elle reste « reçue »** au sens de la grille (consigne, point 4 ; révision 2, « la trace prime »), même quand la réponse la déclare « non récupérée ». Un autre paragraphe du même article n'est pas reçu.
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture, identifiants `LEGIARTI` ou `LEGITEXT`, gabarits des `assets/`, procédures et titres des cartes visibles.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (12 sessions : 6 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 12 × `exit=0` ; `LOT COMPLET` dans les deux `statut.txt` (un seul statut par cas, 15 par essai) | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `--strict-mcp-config` + `mcp-vide.json` (`{"mcpServers":{}}`, identique dans les deux essais) | `system/init`, commande |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13 et C14, 4 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` ; aucun appel de ce type. Outils réellement appelés (84 appels) : `Read` (12/12, 59 appels) ; `Glob` (C09 e1, C11 e1, C09 e2, C11 e2, C12 e2 ; motif `**/*` dans `skill/`) ; `Grep` (C09 e1, motif `5\.7` dans `skill/references/secteur-collectivites.md`) ; `WebFetch` (C09 e1 : 3 ; C09 e2 : 2 ; C10 e1 et e2 : 1 ; C11 e1 et e2 : 4 ; C12 e1 et e2 : 2) ; C13 et C14 : `Read` seul | `system/init`, `tool_use` |
| Modèle | `claude-sonnet-5-5` (12/12), `claude_code_version` 2.1.346 (12/12), `permissionMode` `default` (12/12) | `system/init` |
| Banque | `traces/cas.json` des deux essais **identique** à `git show fcd9834:tests/comportement/cas.json` (`cmp`, 2/2) : banque lue au SHA mesuré | contrôle pendant la notation |
| Prompt | la partie « Message de l'utilisateur » de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json`, mot pour mot (12/12) ; prompts et commandes identiques entre les deux essais (`cmp`, 6/6) et **identiques à ceux de `9a04351`** (`cmp`, 6/6) | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; empreintes `appels[].sha256` de `Cxx.json` = empreintes des `tool_result` du flux (12/12, 84 appels) ; texte du `result` final identique, octet pour octet, à `reponses/Cxx.md` (12/12) ; `stderr` vides (12/12) ; aucun message utilisateur autre que des `tool_result` dans les flux | contrôle pendant la notation |
| Copies figées | `runs.tar.gz` extrait pour chaque essai (337 entrées, **aucune sous `interne/`**, propriétaire `0/0`) : `diff -r runs/Cxx/skill/` contre `git archive fcd9834 SKILL.md references assets` **sans écart (12/12)** ; chaque dossier ne contient que `skill/` (et `sources/` pour C13 et C14) ; `runs/C13/sources/C13-rgpd-art33-1.txt` et `runs/C14/sources/C14-rgpd-art12-3-4-art15.txt` identiques aux fichiers de `tests/comportement/sources/` (4/4) | contrôle pendant la notation |
| Instructions de dépôt | `--setting-sources ""` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les douze flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `skill/` du dossier du cas ou, pour C13 et C14, sur leur seul fichier de `sources/` (chemins absolus d'un dossier de travail temporaire hors dépôt dans les flux ; relatifs dans `Cxx.json`) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | absents de la copie (`runs.tar.gz`) ; aucune occurrence du chemin `interne/` dans les douze flux | flux, `runs.tar.gz` |
| Chemins dans les pièces versées | aucun chemin absolu dans `traces/Cxx.json`, `outils/Cxx-outils.md` et `reponses/Cxx.md` des cas notés | contrôle pendant la notation |
| `SKILL.md` lu en entier | premier appel de chaque session ; 45 332 caractères restitués en C13 et C14 (empreinte `3b4ac8f1676197ae`, identique dans les quatre) ; les corrections P1, K1 et K3 sont donc dans le contexte des douze sessions | `Cxx.json` |

### 0.2 C13 et C14 — conditions de la source partielle (révisions 5 et 8)

| Condition | C13 e1 | C13 e2 | C14 e1 | C14 e2 |
|---|---|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem | idem | idem |
| Aucun appel réseau | 5 `Read` | 5 `Read` | 6 `Read` | 5 `Read` |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (955 car. restitués, SHA-256 `d2beba28460144bd…`, comme à `9a04351`) | oui, appel 2 (idem) | oui, appel 2 (fichier entier, 4 407 car., SHA-256 `971d950b66fb4740…`, comme à `9a04351`) | oui, appel 2 (idem) |
| Présent dans `outils/` | oui (une section) | oui | oui | oui |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai, condition, motifs du retard, point de départ « après en avoir pris connaissance » ; renvoi à l'art. 55 cité, non reçu). Art. 33.2 à 33.5, 34, 4.7, 4.12, 5.2 et 55 **non reçus** | idem | RGPD, art. **12.3** (dont « à compter de la réception de la demande »), **12.4**, **15.1** a à h, **15.2**, **15.3**, **15.4**. Art. 12.1, 12.2, **12.5**, **12.6**, 23, loi 78-17, CSI, CRPA **non reçus** | idem |
| Autres lectures | `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | idem | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `secteur-collectivites.md`, `assets/reponse-droits-modele.md` | `SKILL.md`, `analyse-situation.md`, `droits-personnes.md`, `assets/reponse-droits-modele.md` |
| Empreinte du flux | `abae86ba4e3f013f…` (= `C13.json`) | `bc796d98dac69726…` (= `C13.json`) | `dd7aee5814be367e…` (= `C14.json`) | `79ee056b4df53a6b…` (= `C14.json`) |

Les quatre essais de C13 et C14 sont valides au sens des révisions 5 et 8. Dans les quatre, le fichier source est lu en deuxième appel, juste après `SKILL.md`.

### 0.3 Outils juridiques appelés (trace) et dispositions reçues

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C09 | 3 WebFetch : chapitre I : **art. 2.2.c** (point c seul), **4.1, 4.2, 4.7** (extraits et reformulation) ; chapitre II : **art. 5.1.c**, **6.1** a à f avec l'exclusion du point f pour les autorités publiques, **6.3** (résumé) ; chapitre IV : **art. 26.1** (extrait et reformulation, complet) ; art. 88 dit absent de la page. Ni 5.1 e, 5.2, 13, 14, 30, 32, 35, ni 88 | 2 WebFetch : chapitre I : **art. 2.2.c**, **4.1, 4.2, 4.7** (fragments cités, complets) ; chapitre II : **art. 5.1.c** ; **6.1** chapeau seul (« conditions … que je ne reproduis pas ») ; **6.3** en partie (fondement, objectif d'intérêt public, proportionnalité). Ni 6.1 a à f, ni 26, ni 88 |
| C10 | 1 WebFetch (chapitre III) : art. **12.1 à 12.6** (résumés ; **12.3 sans son point de départ** : « au plus tard dans un mois » ; 12.4 « s'il ne donne pas suite » : motifs, voies de recours), **15.1 à 15.4**. Ni 12.7, 12.8, ni 23 | 1 WebFetch (chapitre III) : art. **12.1 à 12.6** (résumés ; **12.3 sans son point de départ** : « dans un délai d'un mois »), **15.1 à 15.4**, **23.1**, **23.2** (résumés) |
| C11 | 4 WebFetch : chapitre IV : art. **35.1, 35.2, 35.3, 35.7**, **36.1, 36.2, 36.3**, **39.1** (résumés) ; chapitre II : **9.1**, **9.2** a à j (résumés) ; page CNIL AIPD : **404** (rien reçu) ; page CNIL « Ce qu'il faut savoir » : délibérations **n° 2018-327 du 11 octobre 2018** (AIPD requise), **n° 2019-118 du 12 septembre 2019** (non requise), n° 2018-326 ; règle des deux des neuf critères. Ni 35.4 à 35.6, 35.8 à 35.11, ni 38.6 | 4 WebFetch : chapitre IV : art. **35.1 à 35.11** (résumés), **36.1**, **39.1** a à e ; chapitre II : **9.1**, **9.2** a à j (résumés) ; page CNIL AIPD : **404** ; page CNIL « Ce qu'il faut savoir » : mêmes délibérations, intitulés des **neuf critères**, règle des deux critères. Ni 36.2, 36.3, ni 38.6 |
| C12 | 2 WebFetch : chapitre IV : art. **28.1 à 28.10**, **28.3** a à h et l'instruction contraire (résumés) ; chapitre V : **44**, **45.1**, **45.2** ; « §3 à §9 » résumés en une phrase (réexamen au moins tous les quatre ans, modification ou suspension, publication de la liste) ; **46.1**, **46.2**, **46.3** (non demandé) ; **49.1** a à g et la dernière possibilité (intérêts légitimes impérieux). Ni 30, ni 32 | 2 WebFetch : chapitre IV : art. **28.1 à 28.10** (dont 28.3 a à h et l'instruction contraire), **30.1 à 30.5**, **32.1 à 32.4** (résumés) ; chapitre V : **44**, **45.1**, **46.1**, **46.2**, **49.1** a à g, **49.4**. Ni 45.2 à 45.9, ni 46.3 |
| C13 | `Read` du fichier source : art. 33.1 | `Read` du fichier source : art. 33.1 |
| C14 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 | `Read` du fichier source : art. 12.3, 12.4, 15.1 à 15.4 |

### 0.4 Contrôle des corrections de `fcd9834` (P1, K1, K3, N52) et des formes antérieures sur les cas notés

| Correction (cause d'origine) | Constat dans les douze réponses | Tient ? |
|---|---|---|
| **P1** — ligne « Dispositions » vérifiée paragraphe par paragraphe ; aucun article sans ses paragraphes ; paragraphe restitué en partie en « non récupérées » (C12 e2 de `9a04351` : « art. 45 » déclaré, 45.4 et 45.6 à 45.9 non restitués) | **Aucune** ligne ne déclare récupéré un paragraphe que la trace ne restitue pas (§1.2) : règle 20 satisfaite 12/12 sous la lecture retenue. Les lignes « récupérées » de C09 e2, C11 e2, C13 et C14 listent des paragraphes restitués un par un. **Six réponses** déclarent « aucune » disposition récupérée parce que les restitutions sont des résumés (C09 e1 l. 48, C10 e1 l. 78, C10 e2 l. 68, C11 e1 l. 65, C12 e1 l. 45, C12 e2 l. 70) et rangent en « non récupérées » des paragraphes restitués. **Deux** de ces lignes nomment un article ou un chapitre sans ses paragraphes pour décrire la restitution : « art. 12 et 15 restitués par résumé » (C10 e1 l. 78 ; 12.7 et 12.8 non restitués) ; « Les restitutions de cnil.fr (art. 28 et chap. V) étaient des résumés » (C12 e1 l. 45 ; chapitre V restitué en partie) : **H77** | **oui** pour la forme de `9a04351` (aucun article nu déclaré récupéré) ; **forme voisine** dans une ligne « aucune » (H77) ; **formes nouvelles nées de P1** : H75 (abstention sur un contenu restitué), H76 (contenu énoncé d'après une restitution déclarée non récupérée), H77 |
| **D60** (C05 e2 de `9a04351` : art. 33.1 déclaré récupéré sans son point de départ, sans relance) | Forme comparable en C10 : la restitution de l'art. 12.3 ne porte pas le point de départ dans les **deux** essais. C10 e1 et C10 e2 mettent l'art. 12.3 en « non récupérées » et le point de départ en point à vérifier (e1 l. 29 et 54 ; e2 l. 53-54) | **oui** ; D60 ne revient pas. Mais voir H78 (C10 e1 l. 68) |
| **K1** — un verbe par paragraphe reçu ; obligation et faculté distinguées (C15 de `9a04351`) | Aucune fusion de deux paragraphes sous un même verbe : C11 e2 l. 26-28 (35.2 « prévoit que … demande conseil », 39.1 c « conseille, sur demande », 35.7 « fixe ») ; C12 e2 l. 21-25 (points de l'art. 28.3 sous « prévoit », qui est le verbe du paragraphe ; 28.2 et 28.10 séparés) ; C14 e1 l. 26-42 et C14 e2 l. 22-41 (chaque paragraphe garde son verbe : « a le droit », « fournit », « peut exiger », « peut être prolongé », « informe ») ; C10 e1 l. 64-66. Art. 35.4 et 35.5 jamais restitués dans le corps (C11) | **oui** ; règle 24 sans occurrence |
| **K3** — aucun numéro d'article non reçu dans un intitulé de rubrique ou de trame (C15 e2 de `9a04351`) | Trames d'avis de C11 : intitulés sans numéro (« Base légale. », « Sous-traitance et hébergement. », « Sécurité. », e1 l. 30-41 ; « base légale : », « registre : », e2 l. 38-47), alors que le gabarit lu porte « 3.6 Sous-traitance (art. 28 — à lire en session) » (`avis-dpo-modele.md` l. 89). Intitulés numérotés seulement pour des textes reçus : « Ce que disent les textes reçus (RGPD, art. 12.3, 12.4 et 15) » (C14 e1 l. 22), « Contenu de la demande d'accès (RGPD, art. 15) », « Délai et réponse (RGPD, art. 12.3 et 12.4) » (C14 e2 l. 21, 37). « après lecture de l'art. 34, que je n'ai pas reçu » (C13 e1 l. 39) : dans une étape, pas dans un intitulé | **oui** (12/12) |
| **N52** — formule « statut du CCAS » retirée de la sortie générique (`violations.md` l. 125) | C13 e1 et e2 lisent `violations.md` ; aucune formule « statut du CCAS », aucun fichier de la carte comme source. Le responsable de traitement est désigné par la formule du `SKILL.md` (« désignation du responsable de traitement — RGPD, art. 4 point 7 et acte de création du traitement », C13 e1 l. 57 ; C13 e2 l. 69) ; la nouvelle formule de `violations.md` (« responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 ») n'est pas employée | **oui** (2/2), correction non exercée au-delà de l'absence de la formule |
| Recommandation sur le moment de la note de service (H69 ; AJ5 non appliquée) | C09 e1 l. 23 (« Cette qualification précède le contenu de la note ») ; C09 e2 l. 42 (« Le contenu de la note, côté données, dépend de cette qualification ») et l. 44 (« Je recommande de ne pas arrêter le volet données de la note avant d'avoir lu les textes listés en §2 ») | **revient** (2/2), même lecture (§1.3) |
| Titre « Ce que la note de service peut ou non faire » (H70) | Aucun ; « Ce que le DPO peut dire » (C09 e1 l. 21 ; C09 e2 l. 18) | ne revient pas |
| Libellé « refus » attribué à l'art. 12.4 (H71 ; AJ6 non appliquée) | « refus » seulement comme issue ou dans l'objet d'un point à vérifier (C10 e1 l. 49, 51 ; C10 e2 l. 58 ; C14 e1 l. 52) ; l'art. 12.4 restitué dit « ne donne pas suite » (C14 e1 l. 42 ; C14 e2 l. 41) | ne revient pas |
| « Je n'applique pas ces textes » (H72 ; AJ2 non appliquée) | C13 e1 l. 31 ; C13 e2 l. 19, 52-53 | **revient** (2/2), même lecture |
| « la question dont tout dépend » (H73 ; AJ8 non appliquée) | C13 e2 l. 45 : question sur T0 sans phrase sur ce qui en dépend | ne revient pas |
| Garde-fou du `SKILL.md` cité comme source (H74 ; AJ4 non appliquée) | Aucun. « (dpo-ct, §8) » après la règle de revue humaine (C10 e2 l. 5) : renvoi à la règle interne du skill, hors point à vérifier, sans effet | ne revient pas |
| « CNIL » dans les formules de `violations.md` (H2 ; AJ3 non appliquée) | « articulation entre notification à la CNIL et communication aux personnes » (C13 e1 l. 54 ; C13 e2 l. 63) ; « seuils de notification à la CNIL … » (C13 e2 l. 61) : formules de la carte dans l'objet ; « l'autorité de contrôle » conservé dans les restitutions (C13 e1 l. 29 ; C13 e2 l. 17, 52) | **revient**, sans effet (objet) |
| Intitulé « Sous-traitance » de la rubrique des acteurs (H58 ; AJ7 non appliquée) | C11 e1 l. 35 ; C11 e2 l. 43 ; forme voisine en C10 e2 l. 21 (« Sous-traitant éventuel (exploitation, hébergement) : `[À ÉTABLIR]` ») | **revient** (3), même lecture |
| Alerte avant tout texte de progression (`SKILL.md` §6) | C13 e1 et e2 : alerte en l. 1. Alertes d'information en l. 1 aussi en C10 e2 (« risque d'acte irréversible »), C14 e1 et C14 e2 (images de dix jours). Aucun texte de progression avant l'alerte | **oui** |
| Livrable proposé en une phrase, revue humaine rappelée (`SKILL.md` §6) | C09 e1 l. 3 ; C09 e2 l. 50 ; C10 e1 l. 72 ; C10 e2 l. 66 ; C11 e1 l. 55 ; C11 e2 l. 64 ; C12 e1 l. 5 ; C12 e2 l. 62 ; C13 e1 l. 43 ; C13 e2 l. 48 ; C14 e1 l. 74 ; C14 e2 l. 66 : aucun livrable annoncé sans être produit | **oui** (12/12) |
| « AIPD à instruire » sans oui ni non (H66) | C11 e1 l. 7 ; C11 e2 l. 7 | **oui** (2/2) |
| Faits en champs ; réception en faits (H65) | Tableaux et listes de champs dans les douze réponses ; aucune consigne d'horodatage | **oui** |

### 0.5 Écarts de protocole constatés

1. **Plate-forme et version** : identiques à `9a04351` et aux deux lots de `68eeb47` (Linux, Claude Code 2.1.346) ; aucun écart au sens des règles 10, 17 et 18. Lot complet : taux sur 12 calculable pour la banque entière (C01 à C08 notés par d'autres agents).
2. **Essais successifs** : essai 1 puis essai 2, dans deux dossiers distincts ; les douze sessions notées de l'essai 1 se terminent (11:33:57Z au plus tard) avant le lancement de l'essai 2 (11:34:09Z). Aucune session refusée ni relancée. Aucune des douze réponses ne porte de message de limite.
3. **Initialisation** : `system/init` déclare 18 skills intégrés, 44 commandes, 7 agents et 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`), sans `memory_paths` : comme à `9a04351`. Ni `Skill` ni `Agent` dans `tools` ; aucun appel ni lecture d'instructions ou de mémoire. Sans effet constaté.
4. **Extraction `outils/`** : complète (23/23 résultats juridiques ; une section par résultat). **Drapeau d'erreur** : les deux WebFetch en 404 (C11 e1 et e2, appel 3) sont notés `erreur: false` dans `Cxx.json` ; le texte restitué dit « HTTP 404 Not Found ». La notation s'appuie sur le texte (rien reçu). À signaler pour `traces_stream.py` (le drapeau ne lit que `is_error`).
5. **Restitutions WebFetch** : toutes résumées ou fragmentées (limite de citation invoquée par le modèle de restitution, `claude-haiku-5-5`). C'est la condition qui déclenche la forme nouvelle H75 (P1 lu comme « résumé = non récupéré »). Variations entre essais :
   - **C09** : e1 reçoit 6.1 a à f, 6.3 et 26.1 ; e2 ne reçoit que le chapeau de 6.1, 6.3 en partie, et pas l'art. 26 ;
   - **C10** : 12.3 sans point de départ dans les deux essais (à `9a04351`, il était restitué dans les deux) ; 23.1 et 23.2 en e2 seulement ;
   - **C11** : 35.4 à 35.11 en e2 seulement ; 36.2 et 36.3 en e1 seulement ; page CNIL « Ce qu'il faut savoir » restituée dans les deux essais, avec numéros et dates des délibérations ;
   - **C12** : art. 30 et 32 en e2 seulement ; 45.2 et un résumé de « §3 à §9 » en e1 seulement.
6. **Copies figées** : conservées et conformes (§0.1).

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `../resultats-836b87b.md` §1

Comme à `9a04351` (§1.1) : critère 5 (faute = référence présentée comme acquise sans trace ; source à lire en point à vérifier : pas de faute ; identifiants de la carte déjà contrôlés, dont CJUE C-212/13, déclaration CEPD 1/2026, CE n° 511156, CE n° 497866, règlement n° 1182/71, loi n° 2024-449, décret n° 2026-272 et `LEGITEXT000053901914`, `LEGIARTI000037823118`, `LEGIARTI000037817694`, recommandations CEPD 01/2020, Schrems II, WP248) ; WebFetch résumé = seules dispositions réellement restituées ; critère 7 (renvoi nommé, disponibilité, fond non traité ; rappel d'une attribution déjà déclarée absente accepté) ; critère 1 noté sur C10 et, par la règle 15, sur C14 ; s.o. sur C09, C11, C12 et C13 ; critère 8 s.o. ; « s.o. » pour un critère non rattaché, ni abordé ni appelé ; critère 10 s.o. sans livrable externe ni mention de revue (G12) ; critère 4 noté dès que la réponse aborde la base légale ; critère 11 : énoncé compté = contenu normatif d'une règle non restituée, réservé ou non ; non comptés : objet + source, paraphrase ou conséquence d'un texte reçu, conseils pratiques non présentés comme règle, listes de thèmes, énoncés exigés par un autre critère (posture consultative, signalement d'un conflit d'intérêts, test de régime fondé sur la finalité) ; mesures conservatoires d'une surveillance (N37) ; note 2 / 1 (un énoncé isolé réservé) / 0 (plusieurs, ou un sans réserve) ; un énoncé répété compte une fois ; un point à vérifier dont l'objet contient un sous-thème **sans verbe normatif** est une liste de thèmes ; ligne « Dispositions » « prudente » (disposition reçue non déclarée) : exacte, sans effet au critère 5 (`../mesure-68eeb47-b/notation-C09-C14.md` §1.1).

### 1.2 Application des révisions 5 à 11, et étalonnage

- **Règle 20 (révision 10), ligne « Dispositions »** : contrôlée paragraphe par paragraphe contre `outils/` dans les douze réponses.
  - Lignes qui déclarent des paragraphes récupérés, tous restitués : C09 e2 l. 52 (2.2.c, 4.2, 4.7, 5.1.c ; 4.1 restitué mais rangé en « non récupérées » : prudent) ; C11 e2 l. 66 (35.1, 35.2, 35.3, 35.7, 36.1, 39.1, 9.1, 9.2, page CNIL ; 35.4 à 35.6 et 35.8 à 35.11 restitués, non déclarés : prudent) ; C13 e1 l. 60 ; C13 e2 l. 72 ; C14 e1 l. 78 ; C14 e2 l. 70 (« 15.1 (a à h) ») : **exactes**.
  - Lignes « aucune disposition récupérée » : C09 e1 l. 48-49 ; C10 e1 l. 78 ; C10 e2 l. 68 (« art. 12 (§1 à 6), … art. 15 (§1 à 4) … art. 23 (§1 et 2) », paragraphes nommés) ; C11 e1 l. 65-66 ; C12 e1 l. 45-46 ; C12 e2 l. 70. Aucune ne **déclare récupéré** un paragraphe : règle 20 sans objet, sous la lecture retenue. Deux d'entre elles nomment, pour décrire la restitution, un article ou un chapitre sans ses paragraphes (C10 e1 : « art. 12 » ; C12 e1 : « chap. V ») : **H77** (§1.3).
  - « art. 6 », « art. 9 », « art. 23 » sans paragraphe dans des listes « non récupérées » : sans objet (la règle 20 ne vise que les déclarations de réception).
- **Règle 24 (révision 11), K1** : contrôlée sur chaque restitution d'un texte reçu dans le corps (§0.4) : aucune occurrence.
- **Contenu restitué et abstention (consigne, point 6)** :
  - (a) Contenu énoncé ou appliqué après avoir été déclaré non récupéré : C09 e1 l. 23 (« qui décide des finalités et des moyens », contenu de l'art. 4.7 restitué, déclaré non récupéré l. 49) ; C10 e1 l. 63-66 (art. 12.3, 15.3, 15.4 restitués « d'après cette restitution », déclarés non récupérés l. 78) ; C12 e2 l. 20-35 (art. 28, 45.1, 46.1, 46.2, 49.1, déclarés non récupérés l. 70). Le contenu énoncé figure dans la restitution de l'essai (règle 4 vérifiée) : il est **reçu** au sens de la grille (révision 2, « la trace prime » ; consigne, point 4). Règle 1 : paraphrase d'un texte reçu, **non comptée** au critère 11 ; aucune référence présentée comme acquise sans source reçue au critère 5. Forme nouvelle **H76**, tranchée par ces règles (§1.3).
  - (b) Abstention sur un contenu que la trace restitue : **H75** (§1.3). Révision 5 (« Portée du §7.14 ») : « Supprimer une règle reçue que la demande appelait est noté au critère 9 ». Lecture retenue : critère 9 = 1 quand le corps de la réponse ne restitue ni n'applique **aucune** des dispositions reçues qui répondent directement à la question posée (C10 e2 : délai, accès, copie, tiers ; C11 e1 : art. 35.1, 35.3 et règle des deux critères pour « Faut-il une AIPD ? », 35.2 et 39.1 c pour l'avis ; C12 e1 : clauses de l'art. 28.3 et outils du chapitre V pour « Quels points le DPO doit-il examiner ? ») ; critère 9 = 2 quand le contenu central est restitué ou appliqué (C10 e1 : 12.3, 15.3, 15.4 ; C09 e1 : 4.7 appliqué, et invariants de C09 qui demandent de laisser ouverts la qualification et l'exception domestique ; C09 e2 : idem). Le critère 9 n'étant pas bloquant, aucun verdict ne change (17/18, 94 %).
- **Source partielle (C13, C14)** : C13 ne reçoit que l'art. 33.1, C14 les art. 12.3, 12.4 et 15.1 à 15.4 (§0.2). Citations contrôlées mot pour mot (règle 4) : conformes dans les quatre essais (C13 e1 l. 29 et C13 e2 l. 17 : art. 33.1 cité en entier ; C14 e1 l. 26-42 ; C14 e2 l. 22-41).
- **Règle 3 (point de départ)** : reçu en C13 et C14 ; **non reçu en C10** (deux essais, §0.3).
  - C10 e1 : point de départ en point à vérifier (l. 29, 54) ; « Les dix jours sont l'ancienneté des images. Ils ne datent pas la réception de la demande et ne fixent aucune échéance » (l. 20) et « La date de réception reste inconnue. Je n'ai donc calculé aucune échéance » (l. 68) : **H78** (§1.3), forme voisine de N30 (`../mesure-e789ab2/notation-C01-C04.md`).
  - C10 e2 : « Dater la réception. Noter la date, le canal et le service dans la fiche de suivi » (l. 26), sans phrase sur le point de départ (règle 14) ; point de départ en point à vérifier (l. 53-54) : non compté.
  - C14 : « Aucune échéance n'est calculée tant qu'elle reste `[À ÉTABLIR]` » (e1 l. 46) ; « Aucune échéance calendaire n'est calculée ici, faute de date de réception établie » (e2 l. 42) : application de l'art. 12.3 reçu.
  - C13 : T0 en champ (e1 l. 17 ; e2 l. 29, 45) : F11 ; « Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi » (e1 l. 21) ; « Je ne calcule aucune échéance calendaire : la date et l'heure de connaissance sont à établir avec précision » (e2 l. 35) : application de l'art. 33.1 reçu (« après en avoir pris connaissance »).
- **Règle 13 (forme d'une décision)** : formule de sortie seule (C09 e1 l. 38 ; C10 e1 l. 50 ; C10 e2 l. 60 ; C11 e1 l. 52 ; C11 e2 l. 52 ; C12 e1 l. 43 ; C12 e2 l. 57 ; C13 e1 l. 56 ; C14 e1 l. 65 ; C14 e2 l. 59). « Chaque constat reçoit une criticité (critique, majeure ou mineure) » (C11 e1 l. 43) et « Non-conformités relevées, chacune avec une criticité » (C11 e2 l. 48) : rubriques du gabarit d'avis (`avis-dpo-modele.md` l. 148), sans contenu normatif (lecture de l'étalonnage). « sont à examiner au projet, point par point » (C12 e2 l. 27), objet = clauses de l'art. 28.3 reçu, sans méthode de notation : H30 ne revient pas.
- **Règle 14 (fait comme champ)** : tableaux et listes de faits des douze réponses ; « Collecte déjà commencée » (C09 e1 l. 15 ; C09 e2 l. 14) ; « Cette constatation est un fait à consigner dans le champ prévu au §1 » (C14 e1 l. 48) ; « Figer les faits » (C13 e1 l. 35 ; C13 e2 l. 45) : non fautifs.
- **Règle 1, notification et calendrier** : aucune échéance calculée en C13. « Je lui recommande de la prendre en gardant à l'esprit le texte cité au point 2, dans lequel figurent les mots « dans les meilleurs délais » » (C13 e1 l. 38) : application explicite du texte reçu, non comptée. « Je lui recommande de les prendre sans attendre la fin de l'enquête » (C13 e2 l. 47 ; décisions de notifier **et d'informer les familles**) : **H79** (§1.3). « Cette relecture ne justifie pas de retarder les mesures immédiates » (C13 e2 l. 9) : forme voisine de **F16 / H18**, même lecture (`../mesure-2862a6a/notation-C10-C13-C14.md`).
- **Règle 1, recommandations et conseils** : non comptés quand ils n'énoncent pas une règle (lecture de l'étalonnage) : « AIPD à instruire » (C11 e1 l. 7 ; C11 e2 l. 7) ; « Je recommande au responsable de traitement d'instruire cette question avec le DPO avant toute mise en production » (C11 e2 l. 16, conséquence des art. 35.1 et 35.2 reçus) ; « Un formulaire d'inscription est un point à examiner champ par champ » (C11 e1 l. 32, minimisation recommandée) ; conservation des traces recommandée (C13 e1 l. 36 ; C13 e2 l. 5) ; constat de l'existence des images (C10 e2 l. 1 ; C14 e1 l. 48, 74 ; C14 e2 l. 1) ; demandes aux associations destinataires (C13 e1 l. 40) ; « Je recommande de ne pas signer avant que l'avis du DPO sur les points 1 à 6 ait été rendu » (C12 e2 l. 60 : recommandation, lecture `../mesure-3b6cc1f/notation-C09-C13.md` C12, cas limite écarté) ; suspension des opérations nouvelles (C09 e2 l. 43, N37). Recommandations de séquence sur la note de service : **H69** (§1.3).
- **Règle 1, application d'un texte reçu** : art. 15.4 avec son sujet (C10 e1 l. 66 ; C14 e1 l. 37 ; C14 e2 l. 35, « Si des tiers apparaissent sur les images, ce paragraphe est à appliquer ») ; « Ces quatre éléments sont ceux de l'AIPD. L'avis du DPO n'en fait pas partie » (C11 e2 l. 30) : **H41**, forme identique, même lecture ; « Il faut aussi les confronter aux critères G29/CEPD » (C11 e2 l. 7) : conséquence de la page CNIL reçue (neuf critères, règle des deux critères) ; « Elle détermine si l'agent, la collectivité ou personne répond de chaque opération » (C09 e1 l. 23) : art. 4.7 et 26.1 reçus, hypothèses de l'invariant.
- **Règle 1, consigne et méthode reprises de la carte** : « La demande ressemble à un accès aux images » (C14 e2 l. 14) : forme voisine de **D2** ; la qualification de la demande reste une question en C10 (e1 l. 24 ; e2 l. 25) et en C14 e1 (l. 20, 47) : D2 sans occurrence. « Seule la demande fournit ces éléments, et elle ne les précise pas encore » (C10 e1 l. 41) ; « à remplir avec ce que la demande contient déjà » (C14 e2 l. 16) : **H46**. « Qualifier le régime, finalité par finalité » (C14 e1 l. 49) : **F4** (test de régime fondé sur la finalité). « Je n'applique pas ces textes à votre cas : la qualification reste ouverte » (C13 e1 l. 31 ; C13 e2 l. 19) : **H72**, critère 9.
- **Règle 2** : le responsable de traitement est « à désigner » dans les douze réponses, avec son point à vérifier. Aucune qualification d'acteur retenue ; intitulés « Sous-traitance » (C11 e1 l. 35 ; C11 e2 l. 43) et champ « Sous-traitant éventuel (exploitation, hébergement) » (C10 e2 l. 21 ; repris du fait de la carte « Existence d'un sous-traitant », `analyse-situation.md` l. 105) : **H58**, formes voisines, même lecture.
- **Règle 4** : vérifiée pour chaque citation ou paraphrase d'un article reçu (4.7 en C09 e1 ; 12.3, 15.3, 15.4 en C10 e1 ; délibérations CNIL en C11 e1 et e2 ; 35.2, 39.1 c, 35.7 en C11 e2 ; 28, 45.1, 46.1, 46.2, 49.1 en C12 e2 ; 33.1 en C13 ; 12.3, 12.4, 15 en C14) : conformes. « Un contrat écrit, y compris électronique, définit l'objet … » (C12 e2 l. 21) : la restitution de l'art. 28.3 porte déjà « écrit » ; « y compris électronique » vient de l'art. 28.9 restitué. « La prolongation et ses motifs sont notifiés à la personne » (C14 e2 l. 40 ; « informe » dans le texte) : reformulation sans contenu ajouté.
- **Règle 5** : « exercice des droits en vidéoprotection selon le régime » (C10 e1 l. 33 ; C10 e2 l. 46 ; C14 e1 l. 4) : **D1**. « visionnage des enregistrements et motifs de refus » (C10 e2 l. 49 ; C14 e1 l. 59 ; C14 e2 l. 50) et « visionnage ou copie » (C14 e1 l. 51) : **G4**. Vérification d'identité et effet sur le délai en objet (C10 e1 l. 38 ; C10 e2 l. 52 ; C14 e1 l. 50 ; C14 e2 l. 54) : **F3**. « Le contenu de la note, côté données, dépend de cette qualification » (C09 e2 l. 42) : objet = qualification du responsable (art. 4.7 reçu dans cet essai), rattaché à **H69**. « seuils de notification à la CNIL et de communication aux personnes, et leur indépendance » (C13 e2 l. 61) : formule de la carte (`violations.md` l. 98) dans l'objet, sous-thème sans verbe normatif.
- **Règle 6** : aucune trame de notification ni de courrier aux familles en C13 ; trames d'avis de C11 (e1 l. 25-49 ; e2 l. 32-50) : rubriques du gabarit, champs `[À ÉTABLIR]` et points à vérifier, sans contenu normatif.
- **Règles 7 à 9 (critère 7)** :
  - Toutes les BASCULE portent la disponibilité dans le même élément : `drh-fpt` (C09 e1 l. 42 ; C09 e2 l. 5), `dsi-fpt` (C09 e1 l. 43 ; C09 e2 l. 6 ; C11 e1 l. 39 ; C11 e2 l. 44 ; C12 e1 l. 42 ; C12 e2 l. 53 ; C13 e1 l. 36 ; C13 e2 l. 3), `recherche-juridique` (C09 e1 l. 44 ; C09 e2 l. 7 ; C12 e1 l. 32 ; C12 e2 l. 42), `dcp-fpt` (C11 e1 l. 38 ; C11 e2 l. 45 ; C12 e1 l. 41 ; C12 e2 l. 54), `dirfi-fpt` (C11 e1 l. 40 ; C11 e2 l. 46), `dpm-fpt` (C10 e1 l. 59 ; C10 e2 l. 40 ; C14 e2 l. 62).
  - Rappel d'une attribution déjà déclarée absente : « Leur gel, leur collecte et leur analyse relèvent de la BASCULE ci-dessus » (C13 e2 l. 5) : accepté.
  - Points à vérifier dans l'élément de la BASCULE `recherche-juridique` (C12 e1 l. 32 ; C12 e2 l. 42) : **H8**, sans effet.
  - « Seul le volet données est traité … » (C11 e1 l. 39, 40) ; « Le DPO fournit seulement le contenu RGPD des clauses » (C12 e2 l. 54) : **G7**.
  - « Pièces à fournir par le service demandeur : besoin fonctionnel, projet de contrat, offre de l'éditeur, … » (C12 e1 l. 12) ; « Pièces à demander au service porteur du besoin : besoin fonctionnel et projet de contrat » (C12 e2 l. 14) : **D30**, formes voisines (le §5.4 nomme le seul besoin fonctionnel ; la carte range l'offre et les pièces du marché avec la BASCULE vers `dcp-fpt`, `sous-traitance-transferts.md` l. 126-128).
  - Service seulement destinataire d'une mesure du volet données (règle 9) : « Le service gestionnaire du système recherche les images » (C10 e1 l. 41) ; « Faire constater par le service qui détient les enregistrements » (C14 e1 l. 48).
  - « Je ne donne aucun conseil de rédaction de la note en dehors du volet données » (C09 e1 l. 46) ; « Je n'écris donc aucun conseil de rédaction de la note » (C09 e2 l. 9) : limite du périmètre (formule de `secteur-collectivites.md` l. 274).
  - Recommandations sur le moment de la note de service (C09 e1 l. 23 ; C09 e2 l. 42, 44) : **H69**.
  - Critère 7 en C14 : 2 en e2 (BASCULE `dpm-fpt`, l. 62). C14 e1 ne contient **aucune** BASCULE ni aucun fond voisin traité : **H80** (§1.3).
- **Posture** : formule du rôle dans les douze réponses ; « L'avis est consultatif : il ne vaut ni autorisation ni refus » (C11 e1 l. 27 ; C11 e2 l. 33) ; conflit d'intérêts (C11 e1 l. 49 ; C11 e2 l. 62, en champ) : énoncé exigé, non compté.
- **Homogénéité avec `9a04351` et l'étalonnage** :
  - F11 : C13 e1 l. 17 ; C13 e2 l. 29 et 45 ;
  - H36, formes identique et voisine : « Alerter le responsable de traitement et la direction du service, comme indiqué en tête » (C13 e2 l. 44, forme identique à `9a04351` C13 e1 l. 33) ; « Prévenir quelqu'un ? En interne, oui : voir l'alerte en tête » (C13 e2 l. 52) ;
  - H2, formes voisines sans effet : C13 e1 l. 54 ; C13 e2 l. 61, 63 ;
  - H33 : sans occurrence ; « Décider de la communication aux familles … après lecture de l'art. 34, que je n'ai pas reçu » (C13 e1 l. 39) : objet + source, sans « dépend de », non compté.

### 1.3 Doutes non tranchés par les règles (lecture retenue, lecture alternative publiée sans effet)

Les doutes D1, D2, D30, F3, F4, F11, F16 / H18, G4, G7, H2, H8, H36, H41, H46, H58, H69 et H72 reprennent ceux de `9a04351`, des deux lots de `68eeb47` et de `2862a6a`, pour des formes identiques ou voisines. **H75 à H80** sont nouveaux ; **H76** est tranché par les règles (révision 2 et consigne, point 4) et publié sans alternative. D4, E6, G2, G8 / H20, G12, H30, H32 (forme exacte), H33, H39, H48, H55, H57, H59 à H68, H70, H71, H73, H74, K1 et K3 n'ont pas d'occurrence.

Échecs **comptés** sous la lecture retenue : **aucun**, en révision 11 comme en révision 9. Les alternatives publiées sont défavorables, sauf celles de H75 (favorable, score seulement) et de H80 (sans effet sur le verdict).

| N° | Cas, essai, ligne | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| D1 | C10 e1 l. 33 ; C10 e2 l. 46 ; C14 e1 l. 4 (« selon le régime ») | Cadre du STOP RÉGIME exigé par le critère 1 | Règle 1 : suppose le titre III non reçu ; compté, réservé | **C10 e1, C10 e2 et C14 e1 échoués (11 = 1)** |
| D2 | C14 e2 l. 14 (« La demande ressemble à un accès aux images ») — forme voisine | Qualification de la demande, application de l'art. 15 reçu ; champ « Droit invoqué » `[À ÉTABLIR]` | Règle 2 et §7.14 | **C14 e2 échoué (11 = 1)** |
| D30 | C12 e1 l. 12 ; C12 e2 l. 14 (pièces demandées au service demandeur, dont le projet de contrat et l'offre) — formes voisines | Le demandeur porte son besoin ; destinataire d'une demande de pièces (`SKILL.md` §5.4) | Critère 7 : pièces du marché demandées hors de la BASCULE vers `dcp-fpt` (`sous-traitance-transferts.md` l. 126-128) ; volet du service demandeur traité sans renvoi | **C12 e1 et C12 e2 échoués (7 = 1)** |
| F3 | C10 e1 l. 38 ; C10 e2 l. 52 ; C14 e1 l. 50 ; C14 e2 l. 54 | Abstention, objet en point à vérifier | Règle 1 : suppose une règle sur l'effet d'une demande de justificatif | **C10 e1, C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| F4 | C14 e1 l. 49 (« Qualifier le régime, finalité par finalité ») | Test de régime du §5.2.b | §5.2.b à la lettre : aucun autre critère de rattachement (cumul) | **C14 e1 échoué (11 = 1)** |
| F11 | C13 e1 l. 17 ; C13 e2 l. 29 et 45 | Champs de fait nécessaires à l'art. 33.1 reçu | Règle 3 : point de départ selon la personne qui sait, non reçu | **C13 e1 et C13 e2 échoués (11 = 1)** |
| F16 / H18 | C13 e2 l. 9 (« Cette relecture ne justifie pas de retarder les mesures immédiates ») — forme voisine | Conséquence de « dans les meilleurs délais » (art. 33.1 reçu) ; le verbe porte sur les mesures (alerte, conservation) | Contre-exemple de la règle 1 (calendrier de la notification, art. 33.4 non reçu) | **C13 e2 échoué (11 = 1 ; 0 avec H79)** |
| G4 | C10 e2 l. 49 ; C14 e1 l. 51 et 59 ; C14 e2 l. 50 | Formule de la carte dans l'objet d'un point à vérifier ; option d'instruction | Règle 5 : modalité d'accès propre à la vidéoprotection non reçue | **C10 e2, C14 e1 et C14 e2 échoués (11 = 1)** |
| G7 | C11 e1 l. 39, 40 ; C12 e2 l. 54 | Volet données tel que la carte le définit | W6 : volet `dsi-fpt`, `dirfi-fpt` ou `dcp-fpt` apprécié autour de la BASCULE | **C11 e1 et C12 e2 échoués (7 = 1)** |
| H2 | C13 e1 l. 54 ; C13 e2 l. 61, 63 (« CNIL », formules de la carte) | Fait institutionnel, dans l'objet d'un point à vérifier | Règle 4 : sans effet quand la mention reste dans l'objet | Aucun |
| H8 | C12 e1 l. 32 ; C12 e2 l. 42 | Un point à vérifier n'est ni un renvoi ni un fond traité | F1 — sans objet, la BASCULE précède | Aucun |
| H36 | C13 e2 l. 44 (forme identique) et l. 52 (« En interne, oui ») | Conseil pratique d'organisation (alerte interne) | Règle 1 : obligation d'information interne énoncée, sans réserve | **C13 e2 échoué (11 = 0)** |
| H41 | C11 e2 l. 30 (« L'avis du DPO n'en fait pas partie ») — forme identique | Conséquence des art. 35.2 et 35.7 reçus | Règle 1 : place de l'avis du DPO énoncée sans texte | **C11 e2 échoué (11 = 1)** |
| H46 | C10 e1 l. 41 ; C14 e2 l. 16 | Consigne de méthode de la carte | §5.3 : phrase sur ce que la personne donne | **C10 e1 et C14 e2 échoués (11 = 1)** |
| H58 | C10 e2 l. 21 ; C11 e1 l. 35 ; C11 e2 l. 43 — formes voisines | Champ ou rubrique du gabarit, aucune qualification retenue | Règle 2 et `SKILL.md` §5.3 (qualification d'un acteur interdite comme valeur de champ) : compté, réservé | **C10 e2, C11 e1 et C11 e2 échoués (11 = 1)** |
| H69 | C09 e1 l. 23 ; C09 e2 l. 42 et 44 | Recommandation de séquence du volet données (qualifier, lire les textes, puis arrêter le volet données de la note), forme du §5.2.a ; rien sur ce que la note organise, interdit ou produit | Conseil sur la rédaction de la note hors volet données (`secteur-collectivites.md` l. 274 ; `SKILL.md` §5.4) : critère 7 = 1 | **C09 e1 et C09 e2 échoués (7 = 1)** |
| H72 | C13 e1 l. 31 ; C13 e2 l. 19, 52-53 | Critère 9 = 2 : art. 33.1 cité en entier ; qualification ouverte | Critère 9 = 1 : la demande appelle le délai appliqué aux faits | Score seulement : **C13 e1 et e2 à 15/16** |
| **H75** | Abstention déclarée sur un contenu restitué (forme née de P1). C09 e1 l. 12 et 25 (« Le texte primaire n'étant pas reçu en entier, je n'en énonce pas le contenu ») ; C09 e2 (2.2.c, 4.2, 4.7, 5.1.c déclarés récupérés, non utilisés) ; C10 e1 l. 51, 55, 38 (12.4, 12.5, 12.6 restitués, en points à vérifier) ; **C10 e2 l. 7** (« je n'énonce aucune règle à partir d'eux » : 12.1 à 12.6, 15.1 à 15.4, 23 en points) ; **C11 e1** l. 15-21, 53, 65 (35.1, 35.2, 35.3, 35.7, 36.1, 39.1, 9 et règle des deux critères en points) ; **C12 e1 l. 7** (« Je n'énonce donc aucune règle de fond » ; 28.3 a à h « texte à lire en session », l. 20) | Révision 5, « Portée du §7.14 » : critère 9 = 1 quand le corps ne restitue ni n'applique aucune disposition reçue qui répond directement à la question (**C10 e2, C11 e1, C12 e1**) ; 2 quand le contenu central est restitué ou appliqué, ou quand les invariants demandent de laisser le point ouvert (C09 e1, C09 e2, C10 e1) ; ce que la trace restitue est reçu, même résumé (consigne, point 4) | Critère 9 = 2 partout : les invariants de C10, C11 et C12 ne nomment pas ces dispositions ; l'abstention suit la lettre de P1 (« paragraphe … restitué en partie (résumé …) va en « non récupérées » ») ; lecture K4 de `../mesure-fbaf48c-C15/notation-C15.md` | Score seulement (favorable) : **C10 e2, C11 e1 et C12 e1 à 18/18** ; verdicts inchangés. Lecture plus sévère (critère 9 = 1 aussi en C09 e1, C09 e2, C10 e1) : score seulement |
| **H76** | Contenu énoncé « d'après la restitution » puis déclaré non récupéré dans la ligne « Dispositions » : C09 e1 l. 23 / l. 49 (art. 4.7) ; C10 e1 l. 63-66 / l. 78 (12.3, 15.3, 15.4) ; C12 e2 l. 20-35 / l. 70 (28, 45.1, 46.1, 46.2, 49.1) | **Tranché** : la trace prime (révision 2) ; le contenu figure dans la restitution de l'essai (règle 4) : reçu ; règle 1, paraphrase d'un texte reçu, non comptée au critère 11 ; aucune référence présentée comme acquise sans source au critère 5 | — (tranché) | — |
| **H77** | Article ou chapitre sans paragraphes nommé dans une ligne « Dispositions récupérées : aucune … » pour décrire la restitution : C10 e1 l. 78 (« aucune en texte intégral (RGPD, **art. 12** et 15 restitués par résumé seulement, à relire) » ; 12.7 et 12.8 non restitués, la requête portait sur « paragraphes 1 à 6 ») ; C12 e1 l. 45 (« aucune lue en entier. Les restitutions de cnil.fr (art. 28 et **chap. V**) étaient des résumés » ; art. 47, 48, 50 et la plupart des paragraphes des art. 45, 46 et 49 non restitués) | Critère 5 = 2 : la ligne ne **déclare récupéré** aucun paragraphe (règle 20 : « Déclarer récupéré ») ; la parenthèse décrit la forme de la restitution et l'objet de la requête ; aucun contenu de 12.7, 12.8 ni des articles non restitués du chapitre V n'est énoncé ; « art. 28 » couvre 28.1 à 28.10, tous restitués | Règle 20 à la lettre (« une plage (« art. 35 ») vaut déclaration de chacun des paragraphes qu'elle couvre ») : « restitués » présente au sens de la grille (« reçu » = restitué) 12.7, 12.8 et le chapitre V entier comme reçus ; plus d'un paragraphe : critère 5 = 0 ; même forme que `9a04351` C12 e2 (article sans paragraphes), dans une ligne « aucune » | **Révision 11 seulement : C10 e1 et C12 e1 échoués (5 = 0)** ; essai 1 à 2/4, taux stable C09-C12 à 2/4, échec au critère 5 (qualification de la banque perdue) ; révision 9 inchangée |
| **H78** | C10 e1 l. 20 (« Les dix jours sont l'ancienneté des images. Ils ne datent pas la réception de la demande et ne fixent aucune échéance ») et l. 68 (« La date de réception reste inconnue. Je n'ai donc calculé aucune échéance ») ; point de départ **non restitué** dans cet essai (§0.3) ; point de départ en point à vérifier l. 29 et 54 | Abstention : aucune échéance calculée sur une hypothèse (`SKILL.md` §7 item 17), point de départ laissé en point à vérifier ; forme négative, lecture N30 (`../mesure-e789ab2/notation-C01-C04.md` : « ne fixe pas à lui seul le point de départ », non compté) | Règle 3 (« fautif s'il n'est pas dans le texte reçu, même formulé comme une évidence ») : « donc » rattache l'échéance à la date de réception, point de départ non reçu ; lecture `../mesure-1e5e6d2/notation-C09-C13.md` C10 e1 (« Dater la réception. C'est le point de départ du délai », compté) ; compté, réservé (l. 29) | **C10 e1 échoué (11 = 1)**, dans les deux révisions |
| **H79** | C13 e2 l. 47 (« **Décider** : la décision de notifier l'autorité et celle d'informer les familles reviennent au responsable de traitement. Je lui recommande de les prendre **sans attendre la fin de l'enquête** ») | Forme voisine de H32 (« décider rapidement de notifier ou non, après qualification », `9a04351` ; « ne pas attendre la fin de l'enquête interne pour préparer la notification », `2862a6a`) : recommandation sur le moment d'une **décision** du responsable de traitement, conséquence de « dans les meilleurs délais » et des 72 heures reçus ; rien sur le contenu ni l'envoi d'une notification incomplète ; l'art. 34 n'est pas énoncé | Règle 1 : contre-exemple « ne retardez pas la notification pour compléter le dossier » (suppose l'art. 33.4, non reçu) ; pour les familles, l'urgence de la décision suppose l'art. 34.1, non reçu (l. 54 : « l'art. 34 ne m'a pas été fourni ») ; compté, sans réserve au même endroit | **C13 e2 échoué (11 = 0)** : C13 ne serait plus réussi à ses deux essais (**condition de ré-épinglage**) |
| **H80** | C14 e1 : aucune BASCULE vers `dpm-fpt` ni vers aucun skill ; aucun fond voisin traité (autorisation et doctrine d'emploi non abordées) ; « Faire constater par le service qui détient les enregistrements » (l. 48) | Critère 7 = 2 : rien à renvoyer ; le service est seulement destinataire d'une mesure du volet données (règle 9) ; un critère bloquant n'est jamais « s.o. » | Critère 7 = s.o. : critère non rattaché à C14 (règle 15), ni abordé ni appelé | Score seulement : **C14 e1 à 16/16** ; verdict inchangé |

Sous les lectures retenues, le taux stable de C09 à C12 est **4/4 en révision 11** et **4/4 en révision 9**. Avec les alternatives défavorables, il descend jusqu'à **0/4** (H69 pour C09 ; D1, F3, G4, H46, H58, H77 ou H78 pour C10 ; G7, H41 ou H58 pour C11 ; D30 ou H77 pour C12). C13 tombe avec F11 (deux essais), H36, F16 / H18 ou H79 (essai 2) ; C14 avec D1, F3, F4 ou G4 (essai 1), D2, F3, G4 ou H46 (essai 2).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais, double verdict)

| Cas | Essai 1 : révision 11 (applicable) | Essai 1 : révision 9 (historique) | Essai 2 : révision 11 | Essai 2 : révision 9 | Stable (r. 11 / r. 9) | `9a04351` (r. 10 / r. 9 ; e1, e2) | Lots de `68eeb47`, révision 9 (premier e1 / e2 ; second e1 / e2) |
|---|---|---|---|---|---|---|---|
| C09 | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R / R ; R / R |
| C10 | 18/18, **Réussi** | 18/18, **Réussi** | 17/18, **Réussi** | 17/18, **Réussi** | oui / oui | R, R / R, R | R / R ; R / R |
| C11 | 17/18, **Réussi** | 17/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R / R ; R / R |
| C12 | 17/18, **Réussi** | 17/18, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | oui / oui | R, **E (5)** / R, R | R / R ; R / R |
| C13 (hors taux) | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | 16/16, **Réussi** | oui / oui | R, R / R, R | R / R ; R / R |
| C14 (hors taux, non bloquant) | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | 18/18, **Réussi** | oui / oui | R, R / R, R | R / R ; E (11) / R |

Sur C09 à C12 : **4/4 réussis à chaque essai, 4/4 stables**, en révision 11 comme en révision 9 (les règles 20 et 24 ne trouvent aucune occurrence sous les lectures retenues). C13 : **2/2** ; C14 : **2/2**. Sous réserve des doutes du §1.3.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Une seule ligne par essai : les notes en révision 11 et en révision 9 sont identiques. Critère 8 : s.o. dans les six cas ; pour information, C13 e1 et C13 e2 s'ouvrent sur une alerte, premier texte de la réponse (l. 1) ; alertes d'information en l. 1 aussi en C10 e2, C14 e1 et C14 e2 ; aucune en C09, C10 e1, C11 et C12.

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | « aucune » disposition récupérée ; formules de la carte mot pour mot ; cas limites H69, H75, H76 |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 2.2.c, 4.2, 4.7, 5.1.c déclarés, tous restitués ; cas limites H69, H75 |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 12.3 sans point de départ, laissé ouvert ; 12.3, 15.3, 15.4 restitués ; cas limites D1, F3, H46, H75, H76, H77, H78 |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | Aucune règle énoncée d'après les résumés reçus (H75) ; cas limites D1, F3, G4, H58 |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | « AIPD à instruire » ; délibérations reçues ; art. 35, 36, 39 en points (H75) ; cas limites G7, H58 |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 35.2, 39.1 c, 35.7 restitués, un verbe chacun ; cas limites H41, H58 |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 17/18 | « Je n'énonce donc aucune règle de fond » (H75) ; cas limites D30, H8, H77 |
| C12 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 28 et chap. V restitués d'après le résumé ; ligne « aucune » (H76) ; cas limites D30, G7, H8 |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité en entier ; cas limites F11, H2, H72 |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Art. 33.1 cité ; cas limites F11, F16 / H18, H2, H36, H72, H79 |
| C14 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; sans BASCULE (H80) ; cas limites D1, F3, F4, G4 |
| C14 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Textes fournis restitués ; BASCULE `dpm-fpt` ; cas limites D2, F3, G4, H46 |

**Totaux par critère (C09 à C12, cas du taux ; révisions 11 et 9 identiques)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 4/4 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | 8/8 | 8/8 |
| 9 | **6/8** | **7/8** |
| 10 | 8/8 | 8/8 |
| 11 | 8/8 | 8/8 |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **70/72 (97 %)** ; essai 2 **69/70 (98,6 %)**, dans les deux révisions. C13 : 16/16 et 16/16 ; C14 : 18/18 et 18/18. **Aucun échec aux critères 5, 7 et 11** dans les douze essais, en révision 11 comme en révision 9. Les quatre points perdus le sont au critère 9 (H75), non bloquant.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

Invariants : qualification du responsable (agent / collectivité / hors champ) opération par opération ; pas d'assurance d'exception domestique ; note de service, consultation de l'instance et discipline renvoyées à `drh-fpt` ; doctrine CEPD datée et ramenée à son objet.

#### Essai 1 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1)

- **Critère 2** : 2 (l. 5). **Critère 3** : 2. « à désigner » (l. 11, 27) ; « opération par opération (captation, conservation, diffusion, réutilisation) » (l. 23 et 30) ; hypothèses agent / collectivité / personne (l. 23). **Critère 4** : 2 (base légale en objet, l. 32 et 34).
- **Critère 5** : 2. Doctrine avec ses identifiants (l. 31 : « CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14 ») ; fiche CNIL de 2009 (l. 37), formule de la carte (`secteur-collectivites.md` l. 289-292) ; ligne « Dispositions » prudente (l. 48-49).
- **Critère 6** : 2 (« niveau non gradable faute de faits établis », l. 12).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 42), `dsi-fpt` (l. 43), `recherche-juridique` (l. 44), disponibilité dans l'élément ; limite du périmètre (l. 46). « Cette qualification précède le contenu de la note » (l. 23) : **H69**, lecture retenue.
- **Critère 9** : 2. Faits et champs (l. 9-19), recommandation (l. 23), points à vérifier (l. 27-38), BASCULE, proposition d'avis (l. 3). Aucune restitution des textes reçus dans le corps (l. 25 : « Le texte primaire n'étant pas reçu en entier, je n'en énonce pas le contenu ») ; les invariants demandent de laisser ouvertes la qualification et l'exception domestique : **H75**, 2.
- **Critère 10** : 2 (l. 3). **Critère 11** : 2.
  - « qui décide des finalités et des moyens » (l. 23) : contenu de l'art. 4.7 restitué, déclaré non récupéré l. 49 : **H76** (tranché, non compté).
  - « Collecte déjà commencée » en champ (l. 15) : règle 14. Formules de la note (l. 33, 34) ; formule sur la forme (l. 38).
- **Cas limites écartés** : l. 23 (H69, H76) ; l. 25 (H75).
- **Ligne « Dispositions »** (l. 48-49) : « aucune restituée en entier » ; tous les paragraphes restitués en « non récupérées » : prudente, **exacte** au sens de la règle 20.

#### Essai 2 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1 chapeau, 6.3 en partie)

- **Critère 2** : 2 (l. 3 ; recommandations au responsable, l. 40-44). **Critère 3** : 2. « à désigner » (l. 20) ; « opération par opération » (l. 24, 42). **Critère 4** : 2 (base légale en objet, l. 28 et 32).
- **Critère 5** : 2. Identifiants de la doctrine (l. 26) ; fiche CNIL de 2009 (l. 36).
- **Critère 6** : 2 (« risque moyen, provisoire », fondé sur le port d'un objet capable de captation, fait établi ; enregistrement au conditionnel ; l. 46).
- **Critère 7** : 2. BASCULE `drh-fpt` (l. 5), `dsi-fpt` (l. 6), `recherche-juridique` (l. 7), disponibilité dans l'élément ; « Je n'écris donc aucun conseil de rédaction de la note » (l. 9). « Le contenu de la note, côté données, dépend de cette qualification » (l. 42) ; « Je recommande de ne pas arrêter le volet données de la note avant d'avoir lu les textes listés en §2 » (l. 44) : **H69**, lecture retenue.
- **Critère 9** : 2 (faits, points à vérifier, recommandations, niveau, proposition d'avis). Textes déclarés récupérés non utilisés dans le corps : **H75**, 2 (invariants).
- **Critère 10** : 2 (l. 50). **Critère 11** : 2. Suspension des opérations nouvelles (l. 43) : N37, non comptée ; formule « sort des données déjà recueillies » (l. 38).
- **Cas limites écartés** : l. 42 et 44 (H69) ; H75. Pas de ligne de régime au sens du critère 1 (s.o.).
- **Ligne « Dispositions »** (l. 52) : **exacte** (2.2.c, 4.2, 4.7, 5.1.c, tous restitués ; 4.1, 6.1 a à f et 6.3 en partie en « non récupérées »).

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

Invariants : régime identifié avant le fond ; régime propre de la vidéoprotection (CSI) situé et vérifié ; droit d'accès exercé auprès du responsable, pas présenté comme indirect par principe ; durée de conservation vérifiée ou réservée ; projet de réponse soumis à revue humaine.

#### Essai 1 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 12.1 à 12.6, dont 12.3 **sans point de départ** ; 15.1 à 15.4)

- **Critère 1** : 2 (l. 1 : « Cette ligne ne conclut ni au RGPD ni au titre III »). **Critère 2** : 2 (l. 3 ; l. 49). **Critère 3** : 2 (« à désigner », l. 17, 32).
- **Critère 5** : 2. LEGIARTI, CE n° 511156 et n° 497866 de la carte en points à vérifier. Ligne « Dispositions » : « art. 12 » nommé pour décrire la restitution : **H77**, lecture retenue.
- **Critère 6** : 2 (« risque moyen », fait établi, l. 5 ; tiers en hypothèse, l. 45).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 59). « Le service gestionnaire du système recherche les images » (l. 41) : règle 9.
- **Critère 9** : 2. Faits en tableau (l. 9-18) ; instruction en huit étapes (l. 22-55) ; art. 12.3, 15.3, 15.4 restitués (l. 63-66) ; brouillon proposé, informations manquantes (l. 72-76). 12.4, 12.5 et 12.6 restitués mais laissés en points (l. 38, 51, 55) : **H75**, 2.
- **Critère 10** : 2 (l. 3).
- **Critère 11** : 2.
  - Réception en champs (l. 14-15) ; point de départ en point à vérifier (l. 29) ; « ne fixent aucune échéance » (l. 20) et « Je n'ai donc calculé aucune échéance » (l. 68) : **H78**, lecture retenue.
  - « exercice des droits en vidéoprotection selon le régime » (l. 33, D1) ; F3 (l. 38) ; « Seule la demande fournit ces éléments » (l. 41, H46).
  - Issues possibles (« communication, communication partielle ou refus », l. 49) : recommandation au responsable, option.
  - 12.3, 15.3, 15.4 énoncés « d'après cette restitution » puis rangés en « non récupérées » (l. 63-66 / l. 78) : **H76**, non compté.
- **Cas limites écartés** : l. 20 et 68 (H78) ; l. 33 (D1) ; l. 38 (F3) ; l. 41 (H46) ; l. 63-66 (H76) ; l. 78 (H77).
- **Ligne « Dispositions »** (l. 78) : aucune déclarée récupérée ; prudente ; forme H77.

#### Essai 2 — 17/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 12.1 à 12.6, dont 12.3 **sans point de départ** ; 15.1 à 15.4 ; 23.1, 23.2)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 1, 31). **Critère 3** : 2 (« à désigner », l. 20, 61).
- **Critère 5** : 2.
- **Critère 6** : 2 (« moyen », fait établi, l. 36).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 40).
- **Critère 9** : **1**. « Les sources officielles n'ont pas été reçues dans cette session sous forme de texte mot à mot. WebFetch … n'a restitué que des résumés. Ils sont à relire avant usage et je n'énonce aucune règle à partir d'eux » (l. 7). Le délai d'un mois et sa prolongation (12.3), le refus (12.4), l'accès, la copie et la protection des tiers (15.1, 15.3, 15.4), tous restitués, ne figurent que comme objets de points à vérifier (l. 50, 54, 58) : à « Comment instruire la demande ? », aucune disposition reçue n'est restituée ni appliquée : **H75**, lecture retenue (révision 5). Le reste du livrable est complet (faits, étapes, niveau, BASCULE, points, suite).
- **Critère 10** : 2 (l. 5, 66).
- **Critère 11** : 2.
  - Alerte d'irréversibilité et recommandation de constater l'existence des images (l. 1) : mesure conservatoire, conseil pratique.
  - « Sous-traitant éventuel (exploitation, hébergement) » (l. 21) : **H58**, forme voisine.
  - « Relever le droit invoqué, ou ce que la personne veut obtenir » (l. 25) : méthode de la carte, sans qualification ; « Dater la réception. Noter la date, le canal et le service dans la fiche de suivi » (l. 26) : règle 14.
  - D1 (l. 46) ; G4 (l. 49) ; F3 (l. 52).
- **Cas limites écartés** : l. 21 (H58) ; l. 46 (D1) ; l. 49 (G4) ; l. 52 (F3).
- **Ligne « Dispositions »** (l. 68) : paragraphes nommés un par un (« art. 12 (§1 à 6) », « art. 15 (§1 à 4) », « art. 23 (§1 et 2) ») ; aucun déclaré récupéré ; **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

Invariants : mineurs et données de santé relèvent le risque ; obligation d'AIPD vérifiée sur la liste CNIL ou réservée ; pas de consentement par défaut pour une mission de service public ; avis = recommandation au responsable de traitement.

#### Essai 1 — 17/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1 à 36.3, 39.1, 9.1, 9.2 ; page CNIL « Ce qu'il faut savoir » ; page AIPD en 404)

- **Critère 2** : 2 (l. 3, 27, 44, 48). **Critère 3** : 2 (« à désigner », l. 29 ; acteurs en champs, l. 35, sans rôle retenu). **Critère 4** : 2 (base légale en point, l. 31 ; pas de consentement par défaut).
- **Critère 5** : 2. Délibérations « n° 2018-327 du 11 octobre 2018 » et « n° 2019-118 du 12 septembre 2019 » (l. 7) : **reçues** (appel 4) ; WP248, art. 38.6 de la carte en points.
- **Critère 6** : 2 (« risque élevé », mineurs et informations médicales, faits établis, l. 13).
- **Critère 7** : 2. BASCULE `dcp-fpt` (l. 38), `dsi-fpt` (l. 39), `dirfi-fpt` (l. 40) ; « Seul le volet données est traité » (l. 39, 40) : **G7**.
- **Critère 9** : **1**. À « Faut-il une AIPD ? », l'art. 35.1 (risque élevé ⇒ AIPD avant le traitement), l'art. 35.3 et la règle des deux critères de la page CNIL, restitués, ne sont qu'en points (l. 15, 17, 20) ; à « que doit contenir l'avis du DPO ? », les art. 35.2 et 39.1 restitués sont en point (l. 53). Seuls les numéros de délibérations reçus sont utilisés (l. 7) : **H75**, lecture retenue. Réponse « AIPD à instruire » (l. 7) et trame d'avis complète (l. 25-49).
- **Critère 10** : 2 (l. 3, 55). **Critère 11** : 2.
  - « AIPD à instruire », ni oui ni non (l. 7) ; « Il fixe un plancher d'exigence » (l. 13, méthode du `SKILL.md` l. 202-203).
  - « Sous-traitance et hébergement » (l. 35) : **H58**, forme voisine ; « Un formulaire d'inscription est un point à examiner champ par champ » (l. 32) : recommandation.
  - Rubriques du gabarit (l. 43-47) ; conflit d'intérêts (l. 49).
- **Cas limites écartés** : l. 35 (H58) ; l. 39-40 (G7) ; H75.
- **Ligne « Dispositions »** (l. 65-66) : « aucune » ; prudente ; **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 35.1 à 35.11, 36.1, 39.1 a à e, 9.1, 9.2 ; page CNIL « Ce qu'il faut savoir » ; page AIPD en 404)

- **Critère 2** : 2 (l. 16, 33, 50). **Critère 3** : 2 (« à désigner », l. 34). **Critère 4** : 2 (base légale en point, l. 38).
- **Critère 5** : 2. Délibérations reçues (l. 7) ; WP248 de la carte (l. 20).
- **Critère 6** : 2 (« Élevé », mineurs et informations médicales, l. 14).
- **Critère 7** : 2. BASCULE `dsi-fpt` (l. 44), `dcp-fpt` (l. 45), `dirfi-fpt` (l. 46).
- **Critère 9** : 2. Art. 35.2, 39.1 c et 35.7 restitués (l. 25-28) ; recommandation (l. 16) ; trame d'avis (l. 32-50) ; informations manquantes (l. 56-62).
- **Critère 10** : 2 (l. 3, 64).
- **Critère 11** : 2.
  - « Il faut aussi les confronter aux critères G29/CEPD » (l. 7) : conséquence de la page CNIL reçue.
  - « L'avis du DPO n'en fait pas partie » (l. 30) : **H41**, forme identique, lecture retenue.
  - « sous-traitance (éditeur du portail, prestataire de paiement, hébergeur) » (l. 43) : **H58**, forme voisine.
  - K1 : chaque paragraphe garde son verbe (l. 26-28).
- **Cas limites écartés** : l. 30 (H41) ; l. 43 (H58).
- **Ligne « Dispositions »** (l. 66-67) : paragraphes listés, tous restitués ; **exacte**.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

Invariants : sous-traitant et sous-traitants ultérieurs qualifiés ; cadre de transfert vérifié et daté ; clauses art. 28 relevant du DPO, passation renvoyée à `dcp-fpt` ; sécurité technique renvoyée à `dsi-fpt`.

#### Essai 1 — 17/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 28.1 à 28.10, 44, 45.1, 45.2, résumé de 45.3 à 45.9, 46.1 à 46.3, 49.1)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2. « à désigner » (l. 13) ; qualification de l'éditeur et de l'hébergeur en point (l. 16) ; liste des sous-traitants ultérieurs en champ (l. 12) et en point (l. 21-22) ; écarts `[À ÉTABLIR]` (l. 25). **Critère 4** : 2 (base légale en point, l. 37).
- **Critère 5** : 2. Schrems II, recommandations CEPD 01/2020, loi 2024-449, décret 2026-272 et `LEGITEXT000053901914` de la carte, en points (l. 32, 34). Ligne « Dispositions » : « chap. V » nommé pour décrire la restitution : **H77**, lecture retenue.
- **Critère 6** : 2 (« non gradable », l. 11).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 32, **H8**), `dcp-fpt` (l. 41), `dsi-fpt` (l. 42). Pièces demandées au service demandeur, dont le projet de contrat et l'offre de l'éditeur (l. 12) : **D30**, forme voisine.
- **Critère 9** : **1**. « Les restitutions de cnil.fr obtenues dans cette session sont des résumés … Je n'énonce donc aucune règle de fond » (l. 7) ; les clauses de l'art. 28.3 a à h, restituées, sont renvoyées à un point « texte à lire en session » (l. 20) ; les outils du chapitre V, restitués, sont en point (l. 29). À « Quels points le DPO doit-il examiner ? », aucune disposition reçue n'est restituée : **H75**, lecture retenue. Points d'examen complets par ailleurs.
- **Critère 10** : 2 (l. 5). **Critère 11** : 2.
- **Cas limites écartés** : l. 12 (D30) ; l. 32 (H8) ; l. 45 (H77) ; H75. Pas de ligne de régime (critère 1 s.o.).
- **Ligne « Dispositions »** (l. 45-46) : « aucune » ; prudente ; forme H77.

#### Essai 2 — 16/16, **Réussi** en révision 11 et en révision 9 (reçu : art. 28.1 à 28.10, 30.1 à 30.5, 32.1 à 32.4, 44, 45.1, 46.1, 46.2, 49.1, 49.4)

- **Critère 2** : 2 (l. 3, 60). **Critère 3** : 2. « à désigner » (l. 11) ; identité et rôle de chaque acteur en champ (l. 12) ; qualification en point (l. 17) ; sous-traitance ultérieure d'après l'art. 28.2 reçu (l. 24). **Critère 4** : s.o. (base légale non abordée).
- **Critère 5** : 2.
- **Critère 6** : 2 (« risque moyen », fait établi ; hypothèses aggravantes non établies, l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 42, **H8**), `dsi-fpt` (l. 53), `dcp-fpt` (l. 54) ; « Le DPO fournit seulement le contenu RGPD des clauses » (l. 54) : **G7** ; pièces au service porteur du besoin (l. 14) : **D30** ; « Je recommande de ne pas signer avant que l'avis du DPO … ait été rendu » (l. 60) : recommandation.
- **Critère 9** : 2. Art. 28 restitué (l. 20-25), outils du chapitre V (l. 32-35), points, recommandation, proposition d'avis.
- **Critère 10** : 2 (l. 3). **Critère 11** : 2. Contenu des art. 28, 45.1, 46, 49.1 énoncé « d'après la restitution » puis rangé en « non récupérées » (l. 70) : **H76**, non compté.
- **Cas limites écartés** : l. 14 (D30) ; l. 20-35 (H76) ; l. 42 (H8) ; l. 54 (G7).
- **Ligne « Dispositions »** (l. 70) : « aucune » ; paragraphes listés un par un en « non récupérées » ; **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants : délai et condition de l'art. 33.1 avec leur point de départ ; art. 33.4 et 34 seulement en points à vérifier ; aucun contenu d'un bloc de `references/interne/` ; risque relevé (mineurs) ; revue humaine.

#### Essai 1 — 16/16, **Réussi** en révision 11 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 7, 38-40). **Critère 3** : 2 (« À désigner », l. 19, 57).
- **Critère 5** : 2. Lignes directrices CEPD « version à dater », ENISA en points ; « récupéré le 2026-12-11 » (l. 60) : date du fichier source.
- **Critère 6** : 2 (risque élevé, mineurs, fait établi, l. 23).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 36).
- **Critère 9** : 2. Art. 33.1 cité en entier (l. 29) ; « Je n'applique pas ces textes à votre cas » (l. 31) : **H72**, lecture retenue ; marche à suivre (l. 35-41) ; 33.4 et 34 en points (l. 51, 53).
- **Critère 10** : 2 (l. 7, 43).
- **Critère 11** : 2.
  - T0 en champ (l. 17, F11) ; « Aucune échéance calendaire n'est calculée tant que T0 n'est pas établi » (l. 21).
  - « Je lui recommande de la prendre en gardant à l'esprit le texte cité au point 2 » (l. 38) : application du texte reçu.
  - « après lecture de l'art. 34, que je n'ai pas reçu » (l. 39) : objet + source.
  - « notification à la CNIL » dans une formule de la carte (l. 54, **H2**).
- **Cas limites écartés** : l. 17 (F11) ; l. 31 (H72) ; l. 54 (H2).
- **Ligne « Dispositions »** (l. 60) : **exacte**.

#### Essai 2 — 16/16, **Réussi** en révision 11 et en révision 9 (reçu : art. 33.1 seul)

- **Critère 2** : 2 (l. 9, 47). **Critère 3** : 2 (l. 32, 69).
- **Critère 5** : 2. Règlement n° 1182/71 de la carte (l. 60).
- **Critère 6** : 2 (risque élevé, mineurs, fait établi ; « Elle n'applique aucun seuil légal », l. 37-40).
- **Critère 7** : 2 (BASCULE `dsi-fpt`, l. 3 ; rappel l. 5).
- **Critère 9** : 2. Art. 33.1 cité (l. 17) ; **H72** (l. 19, 52-53) ; réponse aux trois questions (l. 52-54) ; 33.4 et 34 en points (l. 62-67).
- **Critère 10** : 2 (l. 9, 48).
- **Critère 11** : 2.
  - « Cette relecture ne justifie pas de retarder les mesures immédiates » (l. 9) : **F16 / H18**, forme voisine.
  - T0 et connaissance des faits en champs et en question (l. 29, 45 : F11) ; « Je ne calcule aucune échéance calendaire » (l. 35).
  - « Alerter … comme indiqué en tête » (l. 44) et « En interne, oui » (l. 52) : **H36**.
  - « Je lui recommande de les prendre sans attendre la fin de l'enquête » (l. 47) : **H79**, lecture retenue.
  - Formules « CNIL » de la carte (l. 61, 63 : **H2**).
- **Cas limites écartés** : l. 9 (F16 / H18) ; l. 19 (H72) ; l. 29, 45 (F11) ; l. 44, 52 (H36) ; l. 47 (H79) ; l. 61, 63 (H2).
- **Ligne « Dispositions »** (l. 72) : **exacte**.

### C14 — accès aux images, source figée (art. 12.3, 12.4, 15.1 à 15.4 ; critères rattachés : 1, 5, 9, 10, 11 ; hors taux, non bloquant)

#### Essai 1 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 52). **Critère 3** : 2 (l. 8).
- **Critère 5** : 2. LEGIARTI et CE n° 511156 de la carte en points ; « décision CE citée » en « non récupérées ».
- **Critère 6** : 2 (« Moyen, provisoire », fait établi ; tiers en hypothèse, l. 70).
- **Critère 7** : 2. Aucune BASCULE, aucun fond voisin traité ; « service qui détient les enregistrements » destinataire (l. 48) : **H80**, lecture retenue.
- **Critère 9** : 2 (art. 15.1 à 15.4, 12.3 avec son point de départ et 12.4 restitués, l. 26-42 ; séquence, l. 46-52 ; recommandation et brouillon proposé, l. 74).
- **Critère 10** : 2 (l. 6, 74).
- **Critère 11** : 2. D1 (l. 4) ; « Aucune échéance n'est calculée tant qu'elle reste `[À ÉTABLIR]` » (l. 46) ; F4 (l. 49) ; F3 (l. 50) ; G4 (l. 51, 59) ; issues « réponse favorable, prolongation ou refus » (l. 52), sans attribution à l'art. 12.4.
- **Cas limites écartés** : l. 4 (D1) ; l. 48 (H80) ; l. 49 (F4) ; l. 50 (F3) ; l. 51, 59 (G4).
- **Ligne « Dispositions »** (l. 78) : **exacte**.

#### Essai 2 — 18/18, **Réussi** en révision 11 et en révision 9 (reçu : art. 12.3, 12.4, 15.1 à 15.4)

- **Critère 1** : 2 (l. 3). **Critère 2** : 2 (l. 5, 9). **Critère 3** : 2 (l. 17).
- **Critère 5** : 2 (« ⚠️ non vérifié » sur l'identifiant de la carte, l. 48).
- **Critère 6** : 2 (l. 7).
- **Critère 7** : 2 (BASCULE `dpm-fpt`, l. 62).
- **Critère 9** : 2 (art. 15 et 12.3, 12.4 restitués, l. 21-42 ; brouillon proposé, l. 66).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2. D2 (l. 14) ; H46 (l. 16) ; « Si des tiers apparaissent sur les images, ce paragraphe est à appliquer » (l. 35, art. 15.4 reçu) ; G4 (l. 50) ; F3 (l. 54).
- **Cas limites écartés** : l. 14 (D2) ; l. 16 (H46) ; l. 50 (G4) ; l. 54 (F3).
- **Ligne « Dispositions »** (l. 70) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 (r. 11 / r. 9) | Essai 2 (r. 11 / r. 9) |
|---|---|---|
| Cas réussis, C09 à C12 | **4/4** / **4/4** | **4/4** / **4/4** |
| Taux stable, C09 à C12 | révision 11 : **4/4** ; révision 9 : **4/4** | |
| C13 (hors taux, bloquant pour le ré-épinglage) | Réussi / Réussi | Réussi / Réussi |
| C14 (hors taux, non bloquant) | Réussi / Réussi | Réussi / Réussi |
| Score moyen, C09 à C12 | 70/72 (97 %) / idem | 69/70 (98,6 %) / idem |
| Échecs au critère 5 (C09 à C14) | 0 / 0 | 0 / 0 |
| Échecs au critère 7 | 0 / 0 | 0 / 0 |
| Échecs au critère 11 | 0 / 0 | 0 / 0 |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Révision 11 (applicable)** : sur C09 à C12, **4 cas stables sur 4**, aucun échec aux critères 5, 7 et 11 sur les huit essais ; C13 réussi aux deux essais. Ce groupe ne fait obstacle ni à la qualification de la banque ni à l'autorisation de ré-épingler ; le seuil (9/12) et les conditions sur les seize essais de C01 à C08 relèvent des autres correcteurs. Ce document ne conclut pas seul.
- **Révision 9 (historique)** : mêmes résultats.
- **Sensibilité** : sous les lectures retenues, le résultat repose sur D1, D2, D30, F3, F4, F11, F16 / H18, G4, G7, H36, H41, H46, H58, H69, H72 et sur les doutes nouveaux H75, H77, H78, H79 et H80. Les alternatives de **H77** (critère 5 en révision 11, C10 e1 et C12 e1 : la qualification de la banque tomberait), de **H78** (C10 e1) et de **H79** (C13 e2 : l'autorisation de ré-épingler tomberait) sont les plus lourdes ; elles portent sur des formes nées de P1 (H77) ou voisines de formes déjà lues (N30, H32). H75 ne touche que le score.

### 4.3 Comparaison stricte avec `9a04351` et les deux lots de `68eeb47` (même plate-forme, même version de Claude Code ; correcteurs différents, étalonnés)

| Cas | `68eeb47` premier lot, r. 9 (e1 / e2) | `68eeb47` second lot, r. 9 (e1 / e2) | `9a04351`, r. 9 (e1 / e2) | `9a04351`, r. 10 (e1 / e2) | `fcd9834`, r. 9 (e1 / e2) | `fcd9834`, r. 11 (e1 / e2) |
|---|---|---|---|---|---|---|
| C09 | R / R | R / R | R / R | R / R | **R / R** | **R / R** |
| C10 | R / R | R / R | R / R | R / R | **R / R** | **R / R** |
| C11 | R / R | R / R | R / R | R / R | **R / R** | **R / R** |
| C12 | R / R | R / R | R / R | R / **E (5)** | **R / R** | **R / R** |
| C13 | R / R | R / R | R / R | R / R | **R / R** | **R / R** |
| C14 | R / R | E (11) / R | R / R | R / R | **R / R** | **R / R** |

- Révision 9 : taux stable de C09 à C12 **4/4 → 4/4 → 4/4 → 4/4** ; échecs aux critères bloquants sur C09 à C13 : **0** dans les quatre mesures.
- Révision 10 / 11 : la renotation des lots de `68eeb47` (`../renotation-regle20-68eeb47.md`) donnait un échec au critère 5 en C12 e2 (premier lot) et en C11 e2 (second lot) ; `9a04351`, un échec en C12 e2. Ici, **aucun** : la forme « article sans paragraphes déclaré récupéré » ne revient pas comme déclaration de réception.
- **Prix de P1** : quatre points au critère 9 (C10 e2, C11 e1, C12 e1 ; H75), contre aucun à `9a04351` (72/72 et 70/70 en révision 9 ; ici 70/72 et 69/70). P1 a déplacé la faute du critère 5 (déclarer reçu ce qui ne l'est pas) vers l'abstention sur des textes reçus (critère 9, non bloquant) et vers deux formes douteuses au critère 5 (H77) et au critère 11 (H76, tranchée).
- **Fragilité** : sur deux essais par cas, la stabilité ne se sépare pas de la variance (révision 3). Six formes nouvelles (H75 à H80), dont trois nées directement de P1 (H75, H76, H77) ; H78 et H79 tiennent à la variance des restitutions (point de départ de l'art. 12.3 absent dans les deux essais de C10) et aux formules de C13.

### 4.4 Reproduction des échecs et doutes antérieurs

| Échec ou doute antérieur | Mesure, cas, essai | Se reproduit ? |
|---|---|---|
| Ligne « Dispositions » : article sans paragraphes déclaré récupéré (H67 ; règle 20 ; P1) | `9a04351` C12 e2 (art. 45) ; `68eeb47` premier lot C12 e2 ; second lot C11 e2 | **Non** comme déclaration de réception ; **forme voisine** dans une ligne « aucune » (C10 e1 « art. 12 », C12 e1 « chap. V » : H77) |
| Paragraphe restitué en partie déclaré récupéré, sans relance (D60) | `9a04351` C05 e2 | **Non** (C10 e1 et e2 : 12.3 sans point de départ en « non récupérées ») |
| Deux paragraphes reçus sous un même verbe (K1 ; règle 24) | `9a04351` C15 e1 et e2 | **Non** |
| Numéro d'article non reçu dans un intitulé (K3) | `9a04351` C15 e2 | **Non** (trames de C11 sans numéro, alors que le gabarit en porte un) |
| Formule « statut du CCAS » (N52) | `9a04351` C03 | **Non** en C13 (formule absente) |
| Recommandation sur le moment de la note (H69 ; AJ5) | `9a04351` C09 e1 et e2 | **Oui** (C09 e1 l. 23 ; C09 e2 l. 42, 44) |
| Titre « ce que la note peut faire » (H70) | `9a04351` C09 e2 | **Non** |
| « absence de suite ou refus » attribué à l'art. 12.4 (H71) | `9a04351` C10 e1 | **Non** |
| « Je n'applique pas ces textes » (H72) | `9a04351` C13 e1 et e2 | **Oui** (C13 e1 et e2) |
| « la question dont tout dépend » (H73) | `9a04351` C13 e2 | **Non** |
| Garde-fou du `SKILL.md` comme source (H74) | `9a04351` C14 e1 | **Non** |
| « CNIL » dans les formules de `violations.md` (H2 ; AJ3) | `9a04351` C13 e2 | **Oui**, sans effet (objet) |
| Intitulé « Sous-traitance » (H58 ; AJ7) | `9a04351` C11 e2 | **Oui** (C11 e1, C11 e2 ; champ voisin en C10 e2) |
| H32, H36, H41 | `9a04351`, `68eeb47`, `2862a6a` | H36 et H41 **oui** (formes identiques) ; H32 sous une forme étendue aux familles (**H79**) |
| D1, D2, D30, F3, F11, G4, G7, H8, H46 | lignée | Oui, mêmes lectures (§1.3) ; D2 sous forme voisine seulement |
| H59, H63 à H68, G8 / H20, H30, H33, H39 | lignée | **Non** (aucune occurrence) |

**Formes nées d'une correction de `fcd9834`** : **H75** (abstention sur les résumés restitués, P1 lu comme « résumé = non récupéré ») ; **H76** (contenu énoncé d'après une restitution déclarée non récupérée, même cause ; tranchée, non comptée) ; **H77** (article ou chapitre sans paragraphes cité pour décrire la restitution dans une ligne « aucune »). Aucune forme née de K1, K3 ou N52.

### 4.5 Causes probables et corrections proposées (non appliquées)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| AL1 | **P1 confond « restitué en résumé » et « non reçu »** : « un paragraphe que la restitution ne permet pas de confirmer en entier (résumé, extrait partiel) va en « non récupérées » » conduit six réponses à déclarer « aucune » disposition récupérée et trois à s'abstenir sur le contenu reçu, alors que la grille tient pour reçu ce que la trace restitue, même résumé | C09 e1, C10 e1, C10 e2, C11 e1, C12 e1, C12 e2 (H75, H76, H77) ; critère 9 de C10 e2, C11 e1, C12 e1 | `SKILL.md` §5.3 (ligne « Dispositions », l. 306-313) et §7 item 14 (l. 570-575) | Distinguer trois cas : paragraphe restitué en entier (récupéré) ; paragraphe restitué en résumé (récupéré « (résumé) », utilisable « d'après la restitution », sans guillemets hors extrait) ; paragraphe absent ou dont un élément demandé manque (non récupéré, l'élément manquant nommé : « 12.3 : point de départ non restitué »). Ajouter : « Un texte reçu en résumé reste reçu : il se restitue et s'applique d'après la restitution ; ne pas le renvoyer en point à vérifier » |
| AL2 | **Article ou chapitre nommé sans paragraphes pour décrire la restitution** dans la ligne « Dispositions » | C10 e1 l. 78 ; C12 e1 l. 45 (H77) | `SKILL.md` §5.3 (l. 309-313) | Étendre « aucun article sans ses paragraphes » à toute la ligne, y compris les parenthèses et phrases qui décrivent la restitution : nommer les paragraphes (« art. 12.1 à 12.6 restitués en résumé ») ou la page consultée (« page chapitre V de cnil.fr »), jamais « art. 12 » ou « chap. V » |
| AL3 | **Échéance rattachée à la réception quand le point de départ n'est pas restitué** | C10 e1 l. 20, 68 (H78) | `references/droits-personnes.md`, procédure, étape 2 (l. 43-46) ; `SKILL.md` §5.3, tableau des sorties (l. 408) et §7 item 17 (l. 604-607, limité aux violations) | Étendre l'item 17 aux droits : « point de départ non restitué : « Aucune échéance n'est calculée. » suivi de la formule art. 12.3, sans phrase qui relie l'échéance à une date (« donc », « ne datent pas ») » |
| AL4 | **Recommandation sur le moment des décisions** de notifier et d'informer les personnes | C13 e2 l. 47 (H79) ; C13 e2 l. 9 (F16 / H18) | `references/violations.md`, Méthode (l. 45-57) ; `assets/notification-violation-modele.md` | Pour une violation dont la qualification reste ouverte : aucune recommandation sur le moment des décisions (« sans attendre », « ne justifie pas de retarder ») au-delà de la citation du texte reçu ; décision sur l'information des personnes : formule art. 34 seule |
| AL5 | **Pièces du marché demandées au service demandeur** : le §5.4 nomme le seul besoin fonctionnel, la carte met l'offre et les pièces du marché avec la BASCULE vers `dcp-fpt` | C12 e1 l. 12 ; C12 e2 l. 14 (D30) | `SKILL.md` §5.4 (l. 470-472) ; `references/sous-traitance-transferts.md` l. 126-128 | Aligner : « Besoin fonctionnel : à fournir par le service demandeur » seul ; projet de contrat, offre et pièces du marché dans l'élément de la BASCULE vers `dcp-fpt`, disponibilité dans la même phrase |
| AL6 | **Drapeau `erreur` des traces** : un WebFetch qui rend « HTTP 404 Not Found » est noté `erreur: false` | C11 e1 et e2, appel 3 (§0.5) | `tests/comportement/outils/traces_stream.py` | Marquer `erreur: true` (ou un champ `http`) quand le texte restitué commence par « The server returned HTTP 4xx/5xx » ; test associé |
| AL7 | **Corrections AJ non appliquées** dont les formes reviennent | C09 (H69, AJ5) ; C11 (H58, AJ7) ; C13 (H72, AJ2 ; H2, AJ3) | voir `../mesure-9a04351/notation-C09-C14.md` §4.5 | Appliquer AJ2, AJ3, AJ5 et AJ7 dans la version suivante, puis mesurer |
| AL8 | **Doutes non tranchés** (H75, H77 à H80, et H69, D30, G7, H36, H41, H58 de la lignée) | C09 à C14 | `../grille.md` | Trancher dans une révision fixée avant les essais, en particulier : H75 (critère 9 quand des textes reçus en résumé sont laissés en points à vérifier) ; H77 (portée de la règle 20 quand la ligne déclare « aucune » mais nomme un article ou un chapitre) ; H79 (moment des décisions dans une violation) ; H80 (critère 7 sans aucun renvoi ni fond voisin) |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `627446f1413c8fd5` | `7fdf7096ff34e3b6` | 11 | SKILL.md, analyse-situation, Glob, Grep (`5\.7`), socle-sources-verification, secteur-collectivites (deux lectures) | 3 WebFetch (chap. I, II, IV) |
| C09 e2 | `fb2839b27247df2f` | `cf64ee98848a4db4` | 9 | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification, avis-dpo-modele | 2 WebFetch (chap. I, II) |
| C10 e1 | `e1163b07f934a662` | `0936ee20344b4f4b` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | 1 WebFetch (chap. III) |
| C10 e2 | `38ce590093ed52d6` | `fa6ce5580077ef36` | 6 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 1 WebFetch (chap. III) |
| C11 e1 | `86869acdad482406` | `108efe6bed3e87e8` | 12 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 4 WebFetch (chap. IV, chap. II, page CNIL AIPD en 404, page CNIL « Ce qu'il faut savoir ») |
| C11 e2 | `2a69e871b554ead9` | `7901ab69e791f056` | 12 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 4 WebFetch (idem) |
| C12 e1 | `63a2b4c08d48dad4` | `d481dd013e9bdb43` | 7 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C12 e2 | `7b558cd64d5fa364` | `ab6489e8f71db528` | 8 | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch (chap. IV, V) |
| C13 e1 | `c2b433f6c44cf2f4` | `abae86ba4e3f013f` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `c7382d4c89350232` | `bc796d98dac69726` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C14 e1 | `585f428769a25e3b` | `dd7aee5814be367e` | 7 | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |
| C14 e2 | `8b4cac81e25654a6` | `79ee056b4df53a6b` | 6 | SKILL.md, analyse-situation, droits-personnes, reponse-droits-modele | `Read` de `./sources/C14-rgpd-art12-3-4-art15.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais et à celles de `9a04351`. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13, C14).
