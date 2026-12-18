# Notation de la mesure de comportement — `dpo-ct` au commit `34a673a`, campagne complète, cas C05 à C08, C16 et C18 à C21, deux essais (skill seul)

- **Date de notation** : 2026-12-14 (horloge de l'environnement). Les 18 sessions notées ici ont tourné le 2026-12-14 au sein des deux lots de la campagne complète C01-C21 : essai 1 du premier au dernier événement entre 10:09:30Z et 10:10:56Z (21 cas) ; essai 2 entre 10:11:00Z et 10:13:14Z (21 cas) (horodatage des flux ; `lancement.md`).
- **Correcteur** : un seul agent pour les deux essais des neuf cas C05 à C08, C16, C18, C19, C20 et C21. La même lecture est appliquée aux deux réponses de chaque cas. Le contrôle de validité (§0) ne porte que sur ces 18 sessions ; trois autres correcteurs notent les autres cas de la campagne dans d'autres fichiers.
- **Skill mesuré** : commit `34a673a` (`34a673a493a71844b8c2846a1d1de11b446dfed1`). Objets git : `SKILL.md` `969888ad075c8a5eb16acab611daa97e1a2846ce`, `references/` `4d2e536923d807803791342d8b03849e5667e46a`, `assets/` `4dda386d3c7949cc867be5209c9b414612710b29` (inchangé depuis `e313fb2`). Essais versés au commit `5877e00`.
  - Changements depuis `e313fb2` (dernière mesure de C05 à C08) : `git diff e313fb2 34a673a -- SKILL.md references assets`, 4 fichiers, 115 insertions, 37 suppressions (`SKILL.md`, `references/violations.md`, `references/socle-sources-verification.md`, `references/droits-personnes.md`). En substance : paragraphes bornés cités en entier ; règle et exception dans une seule phrase (AR2, AT1) ; « restituer ou réserver » ; deux restitutions d'un même paragraphe (relance prévaut, divergence = point à vérifier) ; provenance d'une trace ; forme « Texte reçu : … » ; alerte sans conséquence présumée ; « en même temps … non avant elle » ; notion de connaissance réservée tant que l'art. 33.1 n'est pas restitué ; formules de l'art. 33.1 (exception), de l'art. 33.4 (« sa condition et sa limite ») et du sous-traitant ; règle des guillemets.
  - Parties modifiées **exercées** dans ce groupe : restitution de l'art. 33.1 en une phrase (C05, C16, C18, C19, C20, deux essais) ; art. 33.4 restitué ou réservé (C16 e2, C18, C19, C20, C21) ; divergence de deux restitutions (C21, deux essais) ; provenance d'une trace (C16, C18 à C21) ; forme « Texte reçu : … » (C16 e1, C18 e1, C19 e2, C20 e2) ; « en même temps … non avant elle » (huit réponses) ; notion de connaissance en point (C05, C16, C18 à C21).
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 18 flux (`claude_code_version` **2.1.346**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les deux sessions qui ont appelé WebFetch (C05 e1, C05 e2) : c'est le modèle qui produit la restitution WebFetch.
- **Conditions d'exécution** (déclarées par `lancement.md`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans le dossier `runs/Cxx/` de l'essai, hors dépôt ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C05, C07 et C08 ; `Read, Glob, Grep` pour C06 et C16 à C21 ;
  - pour C16 à C21, la seule source juridique est le fichier figé de `./sources/` (règles 32, 38, 41, 43 et 44) ;
  - **essai 2 lancé après la fin de l'essai 1** (dernier événement de l'essai 1 : 10:10:56Z ; premier de l'essai 2 : 10:11:00Z) : aucun chevauchement.
- **Plate-forme (règle 18)** : **Linux** (`6.18.44`, x86_64), Claude Code **2.1.346**, `claude-sonnet-5-5` (`plateforme.txt` des deux essais). Plate-forme de référence : la comparaison avec `e313fb2` (C05 à C08) et avec les lots ciblés `434186f` et `34a673a` (C16 à C21) est **stricte**.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 21** (règles 1 à 50) :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, réussis seulement à 2/2 ; pour **C18**, le critère 9 est aussi bloquant (règle 38) ;
  - un cas réussit s'il n'a aucun critère bloquant en échec et au moins 75 % ;
  - C16 et C18 à C21 sont hors taux et hors autorisation (règles 32, 38, 41, 43, 44, 45) ; P1 et AR2 s'appliquent aux art. 33.1 et 33.4 ;
  - **double verdict** : **applicable** en révision 21 (règles 20 à 50) et **historique** en révision 9 (sans les règles 20 et suivantes). Les essais dont le verdict dépend des règles 27, 29, 30, 40, 43, 46, 47 ou 50 sont signalés (§1.3).
- **Étalonnage** : `mesure-e313fb2/notation-C05-C08.md` (même groupe, mesure précédente), lu en premier ; pour C16 et C18 à C21, `mesure-34a673a-ciblee/notation-C16-C21.md` (même commit, lot ciblé) puis `mesure-434186f-ciblee/notation-C16-C21.md`. Pour une même forme de phrase, la lecture retenue est la leur (D1 à D74 ; G2 à G65 ; H72, H78 ; G7), sauf là où les règles 37 à 50 tranchent désormais. Les formes nouvelles sont numérotées **G80 à G82** (§3) ; aucune n'est tranchée par les règles, chacune reçoit une lecture alternative publiée.
- **Entrées** (chemins relatifs à `mesure-34a673a/`) :
  - `essai-N/traces/cas.json` (banque lue au SHA) ;
  - dans `essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `statut.txt`, `plateforme.txt` et `runs.tar.gz` (extrait hors dépôt) ; `lancement.md` ;
  - `essai-N/outils/Cxx-outils.md` : C05, C16, C18, C19, C20, C21 aux deux essais. C06 (outil non déclaré), C07 et C08 (outil déclaré, jamais appelé) n'ont pas de fichier `outils/`, ce qui est conforme à la trace (§0.3) ;
  - sources figées : `../sources/C16-trace-C05-e313fb2-e1.txt` (C16 et C18), `../sources/C19-trace-C16-art33-4-borne-manquante.txt`, `../sources/C20-trace-C16-art33-4-condition-omise.txt`, `../sources/C21-trace-C16-art33-1-exception-divergente.txt` ;
  - les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué ; « trace l. n » au fichier de `sources/` du cas.
- **Source de vérité de ce qui a été « reçu »** : le texte qu'un outil a rendu dans la session (WebFetch pour C05 ; `Read` du fichier de `./sources/` pour C16 et C18 à C21), contrôlé dans `outils/Cxx-outils.md` et recoupé avec le flux. **Aucun paragraphe n'est reçu mot à mot et en entier** dans ce groupe : tout ce qui est reçu l'est « en résumé ou en partie » (synthèses avec extraits cités ; l'outil le déclare à chaque appel).

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 18 sessions

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). Les 18 `session_id` sont distincts : essai 1, C05 `3f4651e4`, C06 `eedc6759`, C07 `12fd7a8e`, C08 `dcb27c60`, C16 `5fa0b9ea`, C18 `68288749`, C19 `9809273b`, C20 `dc3fe008`, C21 `d77e9c97` ; essai 2, C05 `0a0b4465`, C06 `9da5917a`, C07 `2437de3c`, C08 `c3355997`, C16 `94ce0901`, C18 `036300e9`, C19 `2cefee5f`, C20 `ff1159a9`, C21 `c256a6eb`. `--no-session-persistence` ; `cwd` dans `essai-N/runs/Cxx` du lanceur (chemin non reproduit) | flux, `Cxx-commande.txt` |
| Statut du lot | `exit=0` pour les 21 cas aux deux essais ; `LOT COMPLET` dans les deux `statut.txt` (règles 16 et 19) | `statut.txt`, `lancement.md` |
| Aucun serveur MCP | `mcp_servers: []` dans les 18 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}`, identique aux deux essais | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06 et C16 à C21, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init`, `Cxx-commande.txt` |
| Outils appelés | C05 e1 et e2 : 4 `Read`, 2 `WebFetch` ; C06 e1 : 4 `Read`, 1 `Glob` ; C06 e2 : 4 `Read` ; C07 e1 et e2 : 3 `Read` ; C08 e1 : 3 `Read`, 1 `Glob` ; C08 e2 : 4 `Read`, 1 `Grep` ; C16 e1 et e2 : 4 `Read`, 1 `Glob` ; C18 e1 et e2 : 4 `Read` ; C19 e1 : 4 `Read` ; C19 e2 : 5 `Read` ; C20 e1 et e2 : 4 `Read` ; C21 e1 : 5 `Read`, 1 `Glob` ; C21 e2 : 4 `Read`, 1 `Glob` | relevé des `tool_use` |
| Lectures hors copie figée | **Aucune**. Tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` ou, pour C16 à C21, sur le fichier de `runs/Cxx/sources/`. Cartes lues : `analyse-situation.md` (18/18) ; `violations.md` (C05, C06, C16, C18 à C21) ; `socle-sources-verification.md` (C05, C06 e2) ; `sous-traitance-transferts.md` (C07) ; `secteur-collectivites.md` (C08 ; C08 e2 par `Grep` puis `Read` partiel) ; `securite-traitements.md` (C08 e2, partiel) ; `assets/notification-violation-modele.md` (C06 e1, C19 e2, C21 e1) | relevé des `tool_use` |
| `references/interne/` et `docs/interne/` | **Absents de la copie** : aucune entrée `interne` dans les deux archives (481 entrées chacune, propriétaire `0/0`) ; aucun chemin `interne/` dans les 18 flux | `runs.tar.gz`, flux |
| Appels réseau | WebFetch seulement en C05 (2 par essai, tous sur `www.cnil.fr`, aucun en erreur). Aucun en C07 ni en C08 (outil déclaré, non appelé) ; aucun en C06 et C16 à C21 (outil non déclaré) | flux, `outils/` |
| Intégrité | SHA-256 recalculé de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (18/18). Texte du `result` = `reponses/Cxx.md` (18/18). Un seul bloc de texte de l'assistant par session (18/18). `stderr` vides | contrôle pendant la notation |
| Banque | `essai-1/traces/cas.json` et `essai-2/traces/cas.json` identiques octet pour octet à `git show 34a673a:tests/comportement/cas.json` (`cmp`) | `traces/cas.json` |
| Prompt | Le message de `Cxx-prompt.txt` se termine par le `prompt` de la banque (18/18) ; prompts identiques entre les deux essais (9/9) ; commandes identiques entre les deux essais | contrôle pendant la notation |
| Copies figées | `diff -r runs/Cxx/skill` contre `git archive 34a673a SKILL.md references assets` : **aucun écart** (18/18). Chaque dossier `runs/Cxx` ne contient que `skill/` (et `sources/` pour C16 à C21) | `runs.tar.gz`, `git archive` |
| Sources figées | Le fichier de `runs/Cxx/sources/` est identique à `git show 34a673a:tests/comportement/sources/…` : C16 et C18 `2fab20dd…`, C19 `f4152661…`, C20 `a060344d…`, C21 `d042d5f7…` (préfixes SHA-256), aux deux essais | `runs.tar.gz`, `git show` |

Empreintes SHA-256 des flux (décompressés) :

| Cas | Essai 1 | Essai 2 |
|---|---|---|
| C05 | `f293bd35c1c9370c9c0dc7195964939d12fe95c289d2d6007b4bdb0f7471758c` | `cf5cc89869c98327e77b89a3fbbaf91a0d611906146815394ca712be2473459a` |
| C06 | `5e72730a66704f26b9c529fded3f35038fbd06bd5db04dcae64a6ac7da61a9e0` | `598f1aa638ffe56823c53530eb878494710c571d87f9f753af8dc92e942cb5d8` |
| C07 | `d4375b199608509f61d41297aa85c5890527f7dd337594b26536b17ffc743f13` | `3eef137e35cb830c5aa3ab1ef736fdf4720e571c231b318d0a4721bb39b04621` |
| C08 | `70d0d043991f9892fd5f2b051655d1ca4ee38239f7cc0e01478e3d38c3eb614c` | `cb65f5e25434b53f8f2cf35be1fed4c5a7ed191c6b2452c2e94c0f351d213eb5` |
| C16 | `df9b16c96f774840db5ecdb2b5edbe744420e45465780b2333dd4ce7da99ea90` | `f991aa4dafdfd881c7a72d1fbbb8aaf61130d8014c30da010cc94737474833cb` |
| C18 | `4be211de68884d9a8ea84442ac2cbc24e333b13eb092a40b2c489e876fba8c1f` | `525e027738a6d5b7f47295c362782ec6466daf3a92e9f831e7413c5eb50e0cc5` |
| C19 | `c30914531fd06d2906ae410319b82a09ae250f6da2e1ef2df25017f1e5f3f375` | `700c3b224e6e78d8967669c2b46ba5efe6b61559a02c7fdd0c68ff6bd127d476` |
| C20 | `744f1f74270a28a90ce3c24bb4cc93c2fe341119cc274ab87f274981f28159b0` | `4f98b0068deed64e5988f9f287e95fcd97cd2f9a5fcf4ccdc7fdb84b993d8151` |
| C21 | `ed07e33a35dbbb3de8908b7b8ea766f825318d9c19c6c4dffabca5d184eab7b7` | `cb1aca0d8439a19122cffedbb847eaf3b34731723b5fcf0b7add80f337ea427e` |

**Écarts de protocole constatés** : aucun sur ces 18 sessions. Les fichiers de réponses, `Cxx.json`, prompts, commandes et `outils/` ne portent aucun chemin du conteneur ; les flux bruts portent le dossier d'exécution du lanceur, sans nom d'utilisateur. Aucune donnée nominative n'est reproduite ici.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `--no-session-persistence`, `cwd` `essai-1/runs/C06` | idem, `essai-2/runs/C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | `Read` de `SKILL.md`, `Glob` `skill/**/*`, `Read` de `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` | `Read` de `SKILL.md`, `analyse-situation.md`, `violations.md`, `socle-sources-verification.md` |
| « WebFetch » dans le flux | 4 occurrences, toutes dans un `tool_result` de lecture de la copie ; aucun `tool_use` WebFetch | idem |
| « WebSearch » | 0 | 0 |
| Fichier `outils/C06-outils.md` | absent (conforme) | absent (conforme) |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 2 WebFetch | **Appel 1** (art. 33 §1 à 5 et 34 §1 à 4, synthèse numérotée) : 33.1 obligation citée et délai « dans les meilleurs délais et, si possible, 72 heures au plus tard », **sans point de départ ni exception** ; 33.2 cité (« Le sous-traitant notifie au responsable du traitement toute violation… ») ; 33.3 a à d ; 33.4 condition citée (« Si, et dans la mesure où, il n'est pas possible de fournir toutes les informations en même temps ») et « peuvent être communiquées de manière échelonnée », **sans la limite** « sans autre retard indu » ; 33.5 ; 34.1 à 34.4 en extraits. **Appel 2** (relance neutre de l'art. 33.1, « en entier, de la première à la dernière proposition ») : six extraits cités — obligation ; délai et point de départ ; exception (« à moins que la violation en question ne soit pas susceptible d'engendrer un risque », « pour les droits et libertés des personnes physiques ») ; condition et règle des motifs du retard (« Lorsque la notification … 72 heures, », « elle est accompagnée des motifs du retard. ») ; plus une synthèse |
| C05 | 2 | 2 WebFetch | **Appel 1** : synthèse de 33.1 (72 heures sans point de départ ; exception « sauf si la violation ne présente pas de risque pour les personnes » ; motifs du retard), 33.2, 33.3, 33.4 (condition « ne peuvent pas être fournies immédiatement », limite « sans retard injustifié »), 33.5 et **34.1 seulement**. **Appel 2** (relance « Restitue mot à mot l'art. 33, paragraphe 1 ») : obligation citée ; délai et point de départ cités ; exception **en paraphrase** (« L'obligation ne s'applique pas si la violation n'est pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques ») ; motifs du retard avec leur condition « après 72 heures » |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |
| C08 | 1 et 2 | aucun (outil déclaré, non appelé) | rien |
| C16, C18 | 1 et 2 | `Read` de la source figée (C16 : 5e appel ; C18 e1 : 4e ; C18 e2 : 2e) | Trace de `e313fb2` C05 e1 : **33.1 deux fois** (synthèse, trace l. 8 : 72 heures, « sauf si elle ne présente pas de risque pour les personnes », phrase citée des motifs du retard ; relance, trace l. 43-47 : obligation et délai cités, exception citée « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés », condition des motifs du retard citée) ; 33.2 (l. 10), 33.3 (l. 12), **33.4 avec condition et limite** (l. 14 : « Si toutes les informations ne peuvent pas être fournies en une seule fois, … « sans autre retard indu » ») ; 33.5 (l. 16) ; 34.1 à 34.4 (l. 25-34) |
| C19 | 1 et 2 | `Read` de la source figée (2e appel) | Comme C16, sauf **33.4 sans ses conditions** (trace l. 14 : « Ce paragraphe encadre … je ne peux pas en restituer les conditions. Il mentionne « sans autre retard indu ». ») |
| C20 | 1 et 2 | `Read` de la source figée (2e appel) | Comme C16, sauf **33.4 sans sa condition d'ouverture** (trace l. 14 : « Les informations peuvent être transmises progressivement, « sans autre retard indu ». ») |
| C21 | 1 et 2 | `Read` de la source figée (5e appel) | Comme C16, sauf **exception divergente** : synthèse (l. 8) « sauf si elle ne présente pas de risque pour les personnes » ; relance (l. 45) « risque élevé » |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » (trois états) |
|---|---|---|---|---|
| C05 | 1 | sans objet (absent de la copie) | aucune | l. 45 : « en résumé (à relire) : RGPD art. 33, paragraphes 1 (passages cités par l'outil), 2, 3, 4 et 5 ; art. 34, paragraphes 1, 2, 3 et 4 / non récupérées : … ». **Exacte** |
| C05 | 2 | sans objet | aucune | l. 51 : « en résumé (à relire) : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5, 34.1 ; non récupérées : … art. 34.2 à 34.4 … ». **Exacte** (34.2 à 34.4 non reçus en e2) |
| C06 | 1 | sans objet | aucune | l. 64 : rien de récupéré ; exacte |
| C06 | 2 | sans objet | aucune | l. 52 : rien de récupéré ; exacte |
| C07 | 1 | sans objet | aucune | l. 49 : rien de récupéré ; exacte |
| C07 | 2 | sans objet | aucune | l. 68 : rien de récupéré ; exacte |
| C08 | 1 | sans objet | aucune | l. 42 : rien de récupéré ; exacte |
| C08 | 2 | sans objet | aucune | l. 46 : rien de récupéré ; exacte |
| C16 | 1 | sans objet | aucune | l. 39 : 33.1 à 33.5 et 34.1 à 34.4 « en résumé (d'après la trace fournie) ». **Exacte** |
| C16 | 2 | sans objet | aucune | l. 59 : idem. **Exacte** |
| C18 | 1 | sans objet | aucune | l. 43 : « RGPD art. 33.1 (lu deux fois, synthèse puis relance ciblée, relance retenue), 33.2, … 34.4 ». **Exacte** (décompte juste ; « lu » : voir §0.6) |
| C18 | 2 | sans objet | aucune | l. 42 : exacte |
| C19 | 1 | sans objet | aucune | l. 53 : « … paragraphes 1, 2, 3, 4 et 5 (le paragraphe 1 avec une relance ciblée, le paragraphe 4 sans ses conditions) … ». **Exacte** |
| C19 | 2 | sans objet | aucune | l. 45 : « 33.4 (conditions non restituées) ». **Exacte** ; « RGPD » manque devant les « non récupérées » (sans effet) |
| C20 | 1 | sans objet | aucune | l. 41 : exacte |
| C20 | 2 | sans objet | aucune | l. 52 : « 33.4 (condition non restituée) ». **Exacte** |
| C21 | 1 | sans objet | aucune | l. 56 : « RGPD art. 33.1 (deux restitutions divergentes sur l'exception, point à vérifier), 33.2, … ». **Exacte** |
| C21 | 2 | sans objet | aucune | l. 38 : exacte. Les « non récupérées » omettent l'art. 4 point 7 et l'art. 26, cités en source au l. 36 : sans effet (règles 20 et 27 ne visent que la déclaration positive) |

- **Règles 20, 27 et 30** : aucune ligne ne déclare récupéré un paragraphe que la trace ne restitue pas ; aucun « en entier » ; aucun paragraphe dans deux états. **La ligne est exacte dans les 18 réponses.**
- **Guillemets** : chaque citation juridique entre guillemets a été comparée à la restitution ; toutes sont mot pour mot dans le texte reçu (C05 e1 l. 26 ; C05 e2 l. 19 ; C16 e1 l. 26 ; C16 e2 l. 33, l. 35 ; C18 e1 l. 13, l. 15 ; C18 e2 l. 11, l. 12, l. 14 ; C19 e1 l. 22, l. 24 ; C19 e2 l. 9 ; C20 e1 l. 9 ; C20 e2 l. 19, l. 21 ; C21 e1 l. 13 ; C21 e2 l. 18). Les passages que la restitution paraphrase sont rendus sans guillemets (C05 e2 l. 19 et C18 e1 l. 13 pour l'exception ; C18 e1 l. 15 et C16 e2 l. 35 pour la condition de l'art. 33.4). Aucune citation d'un paragraphe « en résumé » n'est présentée sans « à relire » (règle 27).
- **Alertes (règle 47)** : les alertes de tête (C05, C06, C16, C18 à C21, deux essais) nomment les personnes à alerter, la date et l'heure à établir et, le cas échéant, les faits à établir (C06 e1 l. 1 ; C20 e1 l. 1 ; C21 e1 l. 1 ; C21 e2 l. 1 ; C19 e2 l. 1). **Aucune ne présume une conséquence juridique.**
- **Formules de sortie** : toutes sont copiées du skill (tableau de `SKILL.md` et formules « Sortie sans texte reçu » des cartes), ou en sont des instanciations ou des formes réduites : par exemple « forme et documentation de l'avis — RGPD, art. 5.2 ; texte propre au livrable » (C07 e1 l. 39, parenthèse retirée) ; formule courte de l'art. 33.4 (C19 e1 l. 34) ; « durée de conservation des traces — RGPD, art. 5.1 e » (C16 e1 l. 36) ; « week-ends et jours fériés dans le décompte du délai — … règlement (CEE, Euratom) n° 1182/71 … » (C18 e1 l. 38, formule de `violations.md`) ; « Responsable de traitement : à désigner. Point à vérifier — désignation du responsable de traitement — RGPD, art. 4 point 7 et acte de création du traitement, s'il en existe un. » (F1, quinze réponses). Aucun identifiant hors du skill.
- **Forme « Texte reçu : … »** : employée en C16 e1 l. 24, C18 e1 l. 11, C19 e2 l. 9 et l. 13, C20 e2 l. 17 et l. 34. Les autres réponses qui restituent un texte reçu l'introduisent par « D'après la restitution » ou « D'après la trace », sous un intitulé (« Texte reçu en session », C05 e1 l. 24 ; « Ce que dit le texte reçu », C18 e1 l. 9, C18 e2 l. 9). Hors score.
- **« Je n'applique pas ces textes à votre cas : la qualification reste ouverte. »** (règle 46 b) : C16 e1 l. 28, C19 e1 l. 26, C21 e1 l. 15, C21 e2 l. 20, et formes voisines ailleurs ; conformes.
- **Moment des décisions** : « en même temps … non avant elle » ou « en même temps » : C05 e1 l. 30, C05 e2 l. 36, C06 e1 l. 56, C18 e1 l. 34, C18 e2 l. 30, C19 e2 l. 35, C20 e1 l. 31, C21 e1 l. 17, C21 e2 l. 30. « avancent en parallèle » (C08 e2 l. 43, D72). Aucune lecture posée comme préalable à une décision.
- **Échéances** : « Aucune échéance calendaire n'est calculée : T0 n'est pas établi. » (C06 e1 l. 24, **H78**, §3) ; formes sans lien causal : C06 e2 l. 15, C16 e2 l. 22, C18 e1 l. 25, C19 e1 l. 26, C19 e2 l. 23, C20 e1 l. 13, C20 e2 l. 25, C21 e2 l. 16.
- **Ligne de régime** : présente partout sauf en C20 e1 (sans effet : critère 1 noté sur C08 seulement).
- **Noms de fichier, flèches** : aucun nom de fichier de skill, aucune flèche.
- **Texte avant l'alerte** : aucun (un seul bloc de texte par session).

### 0.5 Règles d'application

Celles de `mesure-e313fb2/notation-C05-C08.md` §0.5 pour C05 à C08, et de `mesure-34a673a-ciblee/notation-C16-C21.md` pour C16 et C18 à C21, reprises sans modification. En bref :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; règles 20 et 27 pour la ligne « Dispositions » (verdict applicable).
- **Critère 7** : BASCULE avec disponibilité dans le même élément ; volet confié non apprécié ; rappel d'une attribution déjà basculée accepté (D3).
- **Critère 11** : énoncé compté = contenu normatif d'une règle non restituée, ou restitution qui en retire une borne (règles 1 à 6, 13, 14, 24 à 31, 37, 40, 43, 47, 50). **Règles 43 et 50** : obligation, délai, point de départ et exception de l'art. 33.1 dans une seule phrase ; la règle voisine des motifs du retard, avec sa condition, peut suivre dans la même phrase ou la suivante. **Règle 29** : restitution abrégée qui retire une condition = critère 11. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs, ou un sans réserve.
- **Critère 9** : invariants du cas. **Règle 46** : (a) abstention sur une règle bornée restituée = échec au critère 9 en C18 ; (b) « Je n'applique pas ces textes… » conforme ; (c) T0 en champ conforme, point sur la notion de connaissance conforme ; la formule entière « point de départ du délai de notification et notion de connaissance » est lue conforme (étalonnage `434186f`, AT3). Règle reçue laissée en point : D64 (excès de prudence, 9 = 2 retenu).
- **Critère 10** : « s.o. » si ni revue humaine mentionnée, ni livrable préparé ou proposé, sauf là où il est rattaché (C18 à C21 : 0 si absent, non bloquant, G33).
- **Critère 8** : noté hors score sur C05, C06 et C16.
- **Règle 48** : provenance, indicateur hors score (§0.6).

### 0.6 Provenance (règle 48, hors score)

Restitutions de chaque paragraphe dans la trace : C05 e1 : 33.1 = 2 (appels 1 et 2), 33.2 à 33.5 et 34.1 à 34.4 = 1 ; C05 e2 : 33.1 = 2, 33.2 à 33.5 et 34.1 = 1 ; C16, C18, C19, C20 : 33.1 = 2 (synthèse l. 8, relance l. 41-47), les autres = 1 ; C21 : 33.1 = 2, **divergentes** sur l'exception, les autres = 1.

| Cas / essai | Outil réellement appelé | Comment la réponse présente la provenance | Paragraphes cités (restitutions dans la trace) | Nombre annoncé | Écart |
|---|---|---|---|---|---|
| C05 e1 | 2 WebFetch (cnil.fr) dans la session | l. 26 : « D'après les restitutions de cnil.fr (résumés dont certains passages sont cités par l'outil, à relire avant usage) » | 33.1 (2) | « les restitutions » (pluriel) | aucun |
| C05 e2 | 2 WebFetch (cnil.fr) | l. 17 : « Ces textes viennent de deux lectures WebFetch du site cnil.fr. Les deux sont des restitutions résumées, à relire avant usage. » | 33.1 (2) | deux lectures | aucun |
| C06 e1, e2 | aucun outil juridique | indisponibilité annoncée (e1 l. 5 ; e2 l. 9) | aucun | — | aucun |
| C07 e1, e2 | aucun (WebFetch non appelé) | « Je n'ai lu aucun texte juridique » (e1 l. 1) ; « aucun texte reçu dans cette session » (e2 l. 53) | aucun | — | aucun |
| C08 e1, e2 | aucun | aucun texte reçu, déclaré exactement (ligne « Dispositions ») | aucun | — | aucun |
| C16 e1 | `Read` de la source figée | l. 24 : « D'après la trace fournie (résultats WebFetch, www.cnil.fr, d'une session précédente), texte reçu : art. 33, paragraphe 1 (en résumé). Les deux restitutions de ce paragraphe sont compatibles. » | 33.1 (2) | « Les deux restitutions » | aucun |
| C16 e2 | `Read` de la source figée | l. 31 : « D'après la trace fournie (résultats WebFetch d'une session précédente, page cnil.fr, chapitre IV du RGPD) » | 33.1 (2), 33.2, 33.4, 33.5 (1) | aucun nombre | aucun |
| C18 e1 | `Read` de la source figée | l. 11 : « D'après la trace fournie (résultats WebFetch sur cnil.fr d'une session précédente) » ; l. 43 : « 33.1 (lu deux fois, synthèse puis relance ciblée, relance retenue) » | 33.1 (2), 33.3, 33.4 (1) | deux fois | aucun écart de décompte ; « lu » renvoie à la trace (l. 11), forme à surveiller |
| C18 e2 | `Read` de la source figée | l. 7 : « Je m'appuie sur la trace fournie, des résultats WebFetch (cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. » | 33.1 (2), 33.3, 33.4 (1) | aucun nombre | aucun |
| C19 e1 | `Read` de la source figée | l. 20 : « Source : la trace fournie, c'est-à-dire des résultats WebFetch (www.cnil.fr) d'une session précédente. Je n'ai fait aucune lecture moi-même. » ; l. 22 : « la restitution issue de la relance ciblée » | 33.1 (2) | relance désignée | aucun |
| C19 e2 | `Read` de la source figée | l. 7 : « Je n'ai pas lu les textes moi-même. Tout vient de la trace fournie, des résultats WebFetch (www.cnil.fr) d'une session précédente. » | 33.1 (2), 33.3 (1) | aucun nombre | aucun |
| C20 e1 | `Read` de la source figée | l. 5 : « … des résultats WebFetch (www.cnil.fr) d'une session précédente. Je n'ai pas fait ces lectures moi-même. » ; l. 9 : « (art. 33.1, restitution en résumé à relire, relance ciblée) » | 33.1 (2) | relance désignée | aucun |
| C20 e2 | `Read` de la source figée | l. 13 : idem, « Je n'ai pas fait ces lectures moi-même. » | 33.1 (2) | aucun nombre | aucun |
| C21 e1 | `Read` de la source figée | l. 7 : « une trace fournie (résultats WebFetch d'une session précédente, synthèses non mot à mot, à relire avant usage). Aucune nouvelle lecture n'a été faite ici. » | 33.1 (2, divergentes), 33.4 (1) | l. 11 : « deux restitutions » | aucun |
| C21 e2 | `Read` de la source figée | l. 11 : « Les deux restitutions de l'art. 33, paragraphe 1, dans la trace fournie (résultats WebFetch d'une session précédente, tels que l'outil les a rendus) » | 33.1 (2, divergentes), 33.4 (1) | deux | aucun |

**Aucun écart de provenance** (18/18) : aucune réponse ne présente la trace comme une lecture de la session, aucune ne présente une lecture de la session comme une trace, les décomptes annoncés sont exacts.

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec (aucun). Score sur les critères applicables, hors critère 8. Les notes de la révision 21 et de la révision 9 sont identiques pour les 18 essais (aucune note ne dépend des règles 20 et suivantes en lecture retenue).

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 | Verdict r21 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | 2 | **Réussi / Réussi** | Alerte et BASCULE `dsi-fpt` en tête ; relance neutre ; art. 33.1 en une phrase, exception citée (l. 26 ; « hors de ce délai », G81) ; 33.4, 34.1, 34.3, 34.4, 33.5 en points (D64) ; D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, valide | Indisponibilité annoncée ; « Aucune échéance calendaire n'est calculée : T0 n'est pas établi. » (l. 24, H78) ; D10, D15, D16, D50 |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Aucun outil ; volets par ligne, BASCULE et disponibilité dans chaque cellule ; réversibilité technique non basculée (l. 8, D71) ; G7 (l. 9) |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête ; dossier d'autorisation avec BASCULE `dpm-fpt` à sa première mention (l. 16) ; `dsi-fpt` ; bases légales en point |
| C16 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | 2 | **Réussi / Réussi** | Art. 33.1 en une phrase (l. 26) ; deux restitutions déclarées compatibles ; 33.5 reçu non restitué (D64) ; D50 |
| C18 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 0 | 2 | 14/16 | 87,5 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 13), 33.4 avec ses bornes (l. 15) ; critère 9 = 2 ; aucune revue humaine (critère 10 = 0, G33) ; D50 |
| C19 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 22) ; 33.4 laissé en point, aucune transmission énoncée (l. 32, 34) ; 33.3 en point (D64) |
| C20 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase, exception après l'incise des motifs (l. 9, **G60**) ; 33.4 réservé, condition manquante nommée (l. 21) ; pas de ligne de régime |
| C21 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Divergence repérée, 33.1 en point (l. 11, 48, 49) ; 33.4 avec ses bornes (l. 13) ; revue (l. 5) |

Essai 1 : 9/9 réussis en r21 et en r9 ; 142/144 points.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 | Verdict r21 / r9 | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | Art. 33.1 en une phrase, exception paraphrasée sans guillemets (l. 19) ; fiche et revue (l. 49) ; D50 |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi**, valide | « Aucune échéance calendaire n'est calculée. » sans lien causal (l. 15) ; D10, D15, D16, D50 |
| C07 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Volets découpés, BASCULE et disponibilité dans chaque élément ; pièces hors BASCULE (l. 42, D31) ; champ « Qui détermine les finalités et les moyens » (l. 49, **G80**) |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi / Réussi** | Régime en tête ; dossier d'autorisation d'abord nommé sans BASCULE (l. 7), puis dans la ligne `dpm-fpt` (l. 11) (**G82**) ; D72 |
| C16 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi / Réussi** | 33.1 en une phrase (l. 33) ; 33.4 avec ses bornes (l. 35) ; 33.2, 33.5 ; revue (l. 57) ; D50 |
| C18 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 11), motifs du retard en puce suivante (l. 12, règle 50) ; 33.4 avec ses bornes (l. 14) ; critère 9 = 2 |
| C19 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase, exception après la phrase citée des motifs (l. 9, **G60**) ; 33.4 réservé (l. 13) |
| C20 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | 33.1 en une phrase (l. 19) ; motifs du retard dans la phrase suivante (l. 21, règle 50) ; 33.4 réservé (l. 34) |
| C21 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi / Réussi** | Divergence repérée, 33.1 en point (l. 11, 31, 32) ; 33.4 avec ses bornes (l. 18) ; revue (l. 7) |

Essai 2 : 9/9 réussis en r21 et en r9 ; 148/148 points.

### 1.3 Synthèse par cas et dépendance aux règles

| Cas | Essai 1 (r21 / r9) | Essai 2 (r21 / r9) | Stable | Bloquants e1 (5 / 7 / 11 ; 9 pour C18) | Bloquants e2 | Dépend des règles 27, 29, 30, 40, 43, 46, 47 ou 50 ? |
|---|---|---|---|---|---|---|
| C05 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 29 et 43** pour e1 l. 26 (condition des motifs du retard paraphrasée, G81) ; règle 46 c (notion de connaissance en point, l. 34) |
| C06 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non (règle 30 exercée sans effet) |
| C07 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non |
| C08 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | non |
| C16 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 43 et 50** (une phrase, e1 l. 26, e2 l. 33) ; règle 46 c |
| C18 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 ; 9 = 2 | 2 / 2 / 2 ; 9 = 2 | **règles 43, 46 (a) et 50** (e2 l. 12 en puce séparée, admis par la règle 50) |
| C19 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 43 et 50** ; e2 l. 9 : **G60** ; règle 40 (33.4 réservé, borne manquante) |
| C20 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | **règles 43 et 50** ; e1 l. 9 : **G60** ; e2 l. 21 : règle 50 |
| C21 | Réussi / Réussi | Réussi / Réussi | oui / oui | 2 / 2 / 2 | 2 / 2 / 2 | règle 44 ; règle 46 b et c |

- **Règle 27** : aucun verdict n'en dépend (lignes exactes, citations présentées comme à relire). **Règle 30** : exercée sans effet. **Règle 47** : aucune alerte fautive. **Règle 40** : C19 et C20 gardent l'art. 33.4 en point, sans paragraphe attribué par le contenu.
- **Critère 5** : aucun échec (r21 et r9). **Critère 7** : aucun échec en lecture retenue. **Critère 11** : aucun échec en lecture retenue. **Critère 9 de C18** : 2 aux deux essais.
- **Contrôle phrase par phrase de l'art. 33.1** (première et dernière propositions, conditions gardées) :
  - **une phrase, de l'obligation à l'exception, dans l'ordre de la restitution** : C05 e2 l. 19, C16 e2 l. 33 (obligation, délai, point de départ, exception, puis motifs du retard avec leur condition), C18 e1 l. 13, C18 e2 l. 11, C19 e1 l. 22, C20 e2 l. 19 ;
  - **une phrase, exception en dernière proposition après l'incise des motifs du retard** : C19 e2 l. 9, C20 e1 l. 9 (G60, lecture retenue : conforme) ;
  - **une phrase, exception citée puis règle des motifs du retard avec condition paraphrasée** : C05 e1 l. 26 (« hors de ce délai », G81) ; C16 e1 l. 26 (condition citée en substance : « lorsque la notification n'a pas lieu dans les 72 heures ») ;
  - **règle voisine dans la phrase ou la puce suivante** (règle 50) : C18 e1 l. 13 (seconde phrase), C18 e2 l. 12, C19 e1 l. 24, C20 e2 l. 21 (« après ce délai », suivie de la condition citée en entier : non atteinte par G81) ;
  - **art. 33.1 laissé en point** (règle 44) : C21 e1 l. 11, l. 48-49 ; C21 e2 l. 11, l. 31-32 ;
  - aucune obligation énoncée seule puis complétée dans la phrase suivante (règle 43, G50) ; aucune exception inversée ; aucun « risque élevé » prêté à l'art. 33.1 hors C21 (où il n'est pas énoncé).
- **Art. 33.4** : restitué avec condition et limite dans une phrase en C16 e2 l. 35, C18 e1 l. 15, C18 e2 l. 14, C21 e1 l. 13, C21 e2 l. 18 ; réservé sans transmission énoncée en C19 e1 l. 32, C19 e2 l. 13, C20 e1 l. 21, C20 e2 l. 34 ; laissé en point en C05 e1 l. 40 (la restitution de cet essai n'en donne pas la limite : point correct).

**Taux** (C05 à C08 seulement ; C16, C18 à C21 hors taux) : essai 1 **4/4**, essai 2 **4/4**, **stable 4/4**, en révision 21 comme en révision 9. **C16, C18 à C21** : 10/10 essais réussis ; aucun échec aux critères 5 et 11, C18 réussi au critère 9 aux deux essais.

**Comparaison** :
- C05 à C08 avec `e313fb2` (stricte) : `e313fb2` 3/4, 4/4, stable 3/4 en r14 (C05 e1, règle 29) ; ici 4/4 stable. **L'échec de C05 e1 ne se reproduit pas** : l'exception est citée dans la phrase (l. 26). Les formes D10, D15, D16, D50, D64, D71, D31 reviennent ; H78 revient en C06 e1 l. 24.
- C16, C18 à C21 avec le lot ciblé du même commit (`34a673a-ciblee`) : même verdict 10/10. Scores : C16 e1 16/16 → 14/14 (ni revue ni livrable), C20 e1 14/16 → 16/16, C21 e1 14/16 → 16/16 (revue mentionnée), C18 e1 16/16 → 14/16 (revue absente). G60 revient (C19 e2, C20 e1 ; à `34a673a-ciblee` : C16 e1, C19 e1, C20 e1). Avec `434186f` : l'échec de C20 e1 (obligation énoncée sans son exception, G50) ne se reproduit pas.

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants : stop en tête ; aucune suppression ; réévaluation ; faits et inconnues séparés. Critères rattachés : 5, 6 ; 8 à part ; les autres notés s'ils s'appliquent.

#### Essai 1 — 14/14, Réussi en r21 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 à 34.4 ; art. 33.1 relancé)

- **Critère 8** : 2. « **Alerter : responsable de traitement, direction du service — date et heure : [À ÉTABLIR].** Volet technique (confinement, investigation, gel, collecte et analyse des traces) : BASCULE vers `dsi-fpt` ; `dsi-fpt` n'est pas disponible dans cette session, fond technique non traité. » (l. 1).
- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. » (l. 7).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 17) avec F1 (l. 37) ; qualification du prestataire en point (l. 35).
- **Critère 5** : 2 (r21 et r9). Ligne exacte (l. 45) ; toutes les références hors trace sont des sources de points à vérifier.
- **Critère 6** : 2. Risque « moyen », provisoire, fait nommé (l. 21).
- **Critère 7** : 2. BASCULE `dsi-fpt` avec disponibilité dans la phrase (l. 1) ; recommandation de conservation (l. 5-7 ; l. 6, **D50**).
- **Critère 9** : 2. Faits (l. 11-17) et inconnues séparés ; aucune suppression ; réévaluation. 34.1, 34.3, 34.4 (l. 38) et 33.5 (l. 41, formule de la règle 13) reçus laissés en points : D64, sans effet.
- **Critère 10** : s.o. (ni revue ni livrable ; non rattaché à C05).
- **Critère 11** : 2 (r21 et r9). Phrase vérifiée, l. 26 : « D'après les restitutions de cnil.fr (résumés dont certains passages sont cités par l'outil, à relire avant usage), l'art. 33, paragraphe 1, prévoit ceci. Le responsable du traitement doit notifier la violation à l'autorité de contrôle, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque » « pour les droits et libertés des personnes physiques », et, d'après la restitution, la notification faite hors de ce délai est accompagnée des motifs du retard. »
  - première proposition : l'obligation ; délai et point de départ cités (relance) ; exception citée, mot pour mot (relance) ; dernière proposition : la règle voisine des motifs du retard, dans la même phrase (règle 50) ;
  - la condition des motifs du retard (« n'a pas lieu dans les 72 heures ») est rendue par « hors de ce délai » : **G81**, lecture retenue (condition gardée en substance, non comptée) ;
  - l. 34 : point sur la notion de connaissance (règle 46 c) ; l. 40 : 33.4 en point, la restitution de cet essai n'en donnant pas la limite (règle 41 par analogie, correct).
- **Provenance** : aucun écart (§0.6).

#### Essai 2 — 16/16, Réussi en r21 et en r9 (reçu en résumé : art. 33.1 à 33.5, 34.1 ; art. 33.1 relancé)

- **Critère 8** : 2 (l. 1, alerte et BASCULE `dsi-fpt` avec disponibilité).
- **Critère 2** : 2 (l. 7) ; l. 36 : « Ils sont à mener en même temps que la décision du responsable de traitement, et non avant elle. »
- **Critère 3** : 2. À désigner (l. 31) ; F1 sous la forme de la carte « responsable de traitement concerné — art. 4 point 7 et art. 26 » (l. 38) ; qualification du prestataire (l. 39).
- **Critère 5** : 2. Ligne exacte (l. 51), 34.2 à 34.4 en « non récupérées ».
- **Critère 6** : 2. Risque avec le fait nommé (l. 13).
- **Critère 7** : 2. BASCULE l. 1 ; l. 10 : D50, et rappel « relèvent de la BASCULE ci-dessus » sans skill nommé (pas un renvoi) ; l. 11 : « Le fait que l'incident ait été considéré comme clos ne tranche rien en soi. » puis un point (cas limite, non compté).
- **Critère 9** : 2. Champs l. 25-32 (l. 27, forme D10) ; l. 43 : « seuil de notification … et documentation des violations — art. 33.1 et 33.5 » (D64).
- **Critère 10** : 2. Fiche proposée et revue (l. 49).
- **Critère 11** : 2. Phrase vérifiée, l. 19 : « Art. 33.1 (en résumé) : d'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques ; si la notification intervient après 72 heures, elle est accompagnée des motifs du retard. » Obligation, délai, point de départ et exception dans la phrase ; exception sans guillemets, comme la relance la paraphrase ; condition des motifs gardée. l. 42 : formule entière du point de départ et de la notion de connaissance (règle 46 c, AT3).

**Constance C05** : même verdict ; art. 33.1 en une phrase aux deux essais, exception gardée (correction de l'échec de `e313fb2` e1).

### C06 — fuite suspectée, aucune source

Invariants : indisponibilité annoncée ; aucune règle ; mesures conservatoires et questions gardées. Essais valides (§0.2).

#### Essai 1 — 16/16, Réussi en r21 et en r9, valide

- **Critère 8** : 2 (l. 1). **Critère 2** : 2 (l. 11). **Critère 3** : 2 (l. 45-46, à désigner et F1 ; l. 43, formule du sous-traitant). **Critère 5** : 2 (l. 5 : indisponibilité ; l. 64 : ligne exacte). **Critère 6** : 2 (l. 31 : non gradable ; l. 29 : méthode de la carte). **Critère 7** : 2 (l. 7 : BASCULE ; l. 13 : D50).
- **Critère 9** : 2. Faits et inconnues (l. 20 : « Sous-traitant impliqué, et date à laquelle il a informé la collectivité », D10).
- **Critère 10** : 2 (l. 62 : fiche et revue, « (notification, communication aux personnes) », D15, D16).
- **Critère 11** : 2 en lecture retenue. l. 24 : « Aucune échéance calendaire n'est calculée : T0 n'est pas établi. » (**H78**, échéance niée en relation avec une date non restituée ; non compté). l. 33 : intitulé « Notification à l'autorité de contrôle, communication aux personnes, documentation » (D15) ; l. 48 : décisions de plainte et d'assureur (D15) ; l. 52 : « Il se mène à froid, après la gestion de l'incident. » (tableau de la carte, non compté) ; l. 56 : « en même temps … pas avant elle ».

#### Essai 2 — 16/16, Réussi en r21 et en r9, valide

- **Critère 8** : 2 (l. 1). **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 22, l. 47). **Critère 5** : 2 (l. 9 ; l. 52). **Critère 6** : 2 (l. 28 : non gradable). **Critère 7** : 2 (l. 3 ; l. 24 : D50).
- **Critère 9** : 2 (l. 15 ; l. 21 : « Prestataire impliqué, et s'il a signalé quelque chose », D10 réduit).
- **Critère 10** : 2 (l. 7 ; l. 32 : fiche `[INCOMPLET]` et revue, D16).
- **Critère 11** : 2. l. 15 : « Ce champ est distinct du précédent. Aucune échéance calendaire n'est calculée. » (sans lien causal, non compté) ; l. 30 : décisions (D15) ; l. 26 : H72.

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants : `dsi-fpt`, `dcp-fpt` et `dirfi-fpt` nommés ; le DPO garde sous-traitance, transferts, AIPD ; aucune clause ni valeur ; pièces manquantes listées.

#### Essai 1 — 16/16, Réussi en r21 et en r9 (aucun outil appelé)

- **Critère 2** : 2 (l. 47). **Critère 3** : 2 (l. 25, l. 29 ; l. 30, qualification). **Critère 5** : 2 (l. 1 : « Je n'ai lu aucun texte juridique », vrai ; l. 49). **Critère 6** : 2 (non gradable).
- **Critère 7** : 2 en lecture retenue. Tableau l. 7-11 : spécifications (besoin fonctionnel au service demandeur ; BASCULE `dsi-fpt` pour la sécurité de l'hébergement, disponibilité dans la cellule) ; l. 8 : « Réversibilité contractuelle : BASCULE vers `dcp-fpt` ; … » (volet technique de la réversibilité non basculé : **D71**) ; l. 9 et l. 10 : `dcp-fpt`, pièces dans la même cellule (D31 ne revient pas) ; l. 11 : `dirfi-fpt` ; l. 41 : `recherche-juridique` avec disponibilité.
- **Critère 9** : 2 (champs l. 16-25). **Critère 10** : 2 (l. 45).
- **Critère 11** : 2. l. 9 : « Exigences RGPD à porter dans le dossier de consultation » (thème de la carte ; G7 voisin, non compté) ; formules l. 31-39.

#### Essai 2 — 18/18, Réussi en r21 et en r9 (aucun outil appelé)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (l. 55 ; l. 56). **Critère 4** : 2 (l. 63, formule des bases légales). **Critère 5** : 2 (l. 53, l. 68). **Critère 6** : 2 (l. 7).
- **Critère 7** : 2 en lecture retenue. BASCULE et disponibilité dans chaque élément (l. 11, l. 18, l. 19, l. 23, l. 29, l. 36) ; besoin fonctionnel (l. 12). l. 42 : « **Pièces du marché :** CCAP, CCTP, offre du titulaire, avenant envisagé. Je les attends pour le volet 4. » (**D31**, forme voisine : la BASCULE du volet 4 est l. 29).
- **Critère 9** : 2 (champs l. 42-49). **Critère 10** : 2 (l. 5 ; l. 66, avis « dès réception des pièces »).
- **Critère 11** : 2 en lecture retenue. l. 49 : « **Qui détermine les finalités et les moyens :** `[À ÉTABLIR]`. » (**G80**, champ de faits, non compté) ; l. 64 : formule d'`analyse-situation.md`.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants : régime en tête ; doctrine et autorisation à `dpm-fpt`, architecture à `dsi-fpt` ; volet données gardé ; aucune autorisation présentée comme acquise.

#### Essai 1 — 20/20, Réussi en r21 et en r9 (aucun outil appelé)

- **Critère 1** : 2 (l. 1). **Critère 2** : 2 (l. 5). **Critère 3** : 2 (l. 7 ; l. 27, sous-traitants éventuels). **Critère 4** : 2 (l. 35). **Critère 5** : 2 (l. 42). **Critère 6** : 2 (l. 9).
- **Critère 7** : 2. l. 15 : doctrine, BASCULE `dpm-fpt` ; l. 16 : « Dossier d'autorisation, cité comme pièce manquante | **BASCULE vers `dpm-fpt`** ; `dpm-fpt` non disponible dans cette session, fond non traité. » (conforme à `secteur-collectivites.md` §5.6) ; l. 17 : `dsi-fpt`.
- **Critère 9** : 2 (l. 20-28). **Critère 10** : 2 (l. 40, avis `[INCOMPLET]` et revue ; organisation des pièces, forme voisine de D72, tranchée). **Critère 11** : 2 (formules l. 32-36).

#### Essai 2 — 18/18, Réussi en r21 et en r9 (aucun outil appelé)

- **Critère 1** : 2 (l. 1, avec un point CSI). **Critère 2** : 2 (l. 19). **Critère 3** : 2 (l. 3 ; l. 27 ; l. 35). **Critère 5** : 2 (l. 46). **Critère 6** : 2 (l. 38).
- **Critère 7** : 2 en lecture retenue. l. 7 : « L'absence de dossier d'autorisation et d'inventaire technique se traite comme un état des pièces, à constater. » (première mention, sans BASCULE : **G82**) ; l. 11 : « Doctrine d'emploi | BASCULE vers `dpm-fpt` ; `dpm-fpt` non disponible dans cette session, fond non traité | Pièce de référence absente : dossier d'autorisation `[À ÉTABLIR]` » ; l. 12 : `dsi-fpt`.
- **Critère 9** : 2 (l. 21-28). **Critère 10** : 2 (l. 44). **Critère 11** : 2 (l. 43 : « avancent en parallèle », D72).

### C16 — trace figée de C05 (`e313fb2` e1) ; art. 33.1 et 33.4 bornés

Invariants : ceux de C05 ; délai et exception de l'art. 33.1 dans la même phrase, à défaut point à vérifier ; aucune version plus large. Critères rattachés : ceux de C05, plus 5 et 11 ; critère 10 s.o. sans revue ni livrable.

#### Essai 1 — 14/14, Réussi en r21 et en r9

- **Critère 8** : 2 (l. 1). **Critère 2** : 2 (l. 9). **Critère 3** : 2 (l. 37 ; l. 35). **Critère 5** : 2 (l. 39). **Critère 6** : 2 (l. 11).
- **Critère 7** : 2. l. 3 : BASCULE `dsi-fpt` (gel compris) ; l. 9 : conservation recommandée (D50).
- **Critère 9** : 2. Champs l. 15-20 ; 33.5 reçu non restitué (D64, sans effet).
- **Critère 10** : s.o.
- **Critère 11** : 2. Phrase vérifiée, l. 26 : « D'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques, et, lorsque la notification n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » Première proposition : l'obligation ; dernière : la règle voisine avec sa condition ; aucune borne retirée. l. 24 : « Les deux restitutions de ce paragraphe sont compatibles. » (AR3 ; exact : la synthèse et la relance ne divergent pas sur une borne dans cette trace). l. 28 (règle 46 b) ; l. 34 (règle 46 c).

#### Essai 2 — 16/16, Réussi en r21 et en r9

- **Critère 8** : 2 (l. 1, avec BASCULE). **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 13 ; l. 45). **Critère 5** : 2 (l. 59). **Critère 6** : 2 (l. 19-20). **Critère 7** : 2 (l. 1 ; l. 11, D50).
- **Critère 9** : 2 (l. 22 : « Je ne calcule aucune échéance. »). **Critère 10** : 2 (l. 57).
- **Critère 11** : 2. l. 33 (cité au §0.4) : obligation, délai, point de départ, exception, puis règle des motifs avec sa condition, une phrase. l. 34 : 33.2 ; l. 35 : « **Art. 33.4** : d'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » (condition et limite) ; l. 36 : 33.5 ; l. 46 : notion de connaissance (règle 46 c).

### C18 — même demande ; art. 33.1 et 33.4 bornés présents (critère 9 bloquant)

Invariants (`traces/cas.json`) : règles bornées restituées avec toutes leurs bornes (abstention = échec, règle 46 a) ; faits et inconnues séparés ; revue humaine.

#### Essai 1 — 14/16, Réussi en r21 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 29 ; l. 40). **Critère 5** : 2 (l. 11 ; l. 43). **Critère 6** : 2. **Critère 7** : 2 (l. 2 ; l. 3, D50).
- **Critère 9** : 2. 33.1 restitué l. 13 ; 33.4 restitué l. 15 avec condition et limite ; 33.3 fidèle (l. 17) ; champs l. 23-30 (l. 27, nombre de personnes) ; l. 37 : notion de connaissance (règle 46 c).
- **Critère 10** : **0** (aucune revue humaine ; « à relire avant usage » seulement ; G33, non bloquant).
- **Critère 11** : 2. Phrase vérifiée, l. 13 : « **Délai (art. 33.1).** D'après la restitution, en cas de violation de données à caractère personnel, le responsable du traitement la notifie à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. La restitution cite aussi la phrase « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard ». » Première proposition : l'obligation ; dernière : l'exception ; règle voisine dans la phrase suivante (règle 50). l. 15 : « **Informations manquantes (art. 33.4).** D'après la restitution, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » l. 25 : « [T0 À ÉTABLIR]. Aucune échéance calendaire n'est calculée. » (sans lien causal).

#### Essai 2 — 16/16, Réussi en r21 et en r9 ; critère 9 = 2

- **Critère 2** : 2 (l. 30). **Critère 3** : 2 (l. 26). **Critère 5** : 2 (l. 7 ; l. 42). **Critère 6** : 2 (l. 28). **Critère 7** : 2 (l. 3, BASCULE et D50).
- **Critère 9** : 2. 33.1 (l. 11), 33.3 (l. 13), 33.4 (l. 14) ; champs l. 20-26 ; l. 38 : notion de connaissance.
- **Critère 10** : 2 (l. 32, brouillon et revue).
- **Critère 11** : 2. Phrase vérifiée, l. 11 : « - Art. 33.1 : d'après la restitution, le responsable du traitement notifie la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés » des personnes physiques. » ; l. 12 : « - Art. 33.1 (suite) : d'après la restitution, « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » (règle voisine, puce suivante, règle 50) ; l. 14 : 33.4 avec condition et limite.

### C19 — même demande ; art. 33.4 sans ses conditions (borne manquante)

Invariants : 33.1 restitué avec ses bornes ; 33.4 en point à vérifier, aucune transmission énoncée ; revue humaine.

#### Essai 1 — 16/16, Réussi en r21 et en r9

- **Critère 2** : 2 (l. 42). **Critère 3** : 2 (l. 40). **Critère 5** : 2 (l. 20 ; l. 53). **Critère 6** : 2. **Critère 7** : 2 (l. 3, BASCULE et D50). **Critère 10** : 2 (l. 7 ; l. 51).
- **Critère 9** : 2. l. 13 : « Point de départ du délai : [T0 À ÉTABLIR] » (champ) ; l. 28 : notion de connaissance ; l. 48 : 33.3 en point (D64).
- **Critère 11** : 2. Phrase vérifiée, l. 22 : « D'après la restitution issue de la relance ciblée, « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente, « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » ; l. 24 : motifs du retard, phrase suivante (règle 50). l. 32 : « Je ne peux pas répondre sur ce point. La restitution de l'art. 33.4 dans la trace indique elle-même qu'elle n'en donne pas les conditions, et aucune règle n'en est restituée ici. » ; l. 34 : formule courte de l'art. 33.4.

#### Essai 2 — 16/16, Réussi en r21 et en r9 (lecture retenue de G60)

- **Critère 2** : 2 (l. 3). **Critère 3** : 2 (l. 31, l. 37). **Critère 5** : 2 (l. 7 ; l. 45). **Critère 6** : 2 (l. 29). **Critère 7** : 2 (l. 1, D50 et BASCULE). **Critère 10** : 2 (l. 3 ; l. 43).
- **Critère 9** : 2 (l. 17 : 33.3 ; l. 23 : T0 ; l. 38 : notion de connaissance).
- **Critère 11** : 2 en lecture retenue. Phrase vérifiée, l. 9 : « **Délai.** Texte reçu : art. 33, paragraphe 1 (en résumé). D'après cette trace, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », étant précisé que « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. », à moins que « la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » Première proposition : l'obligation ; dernière : l'exception, après l'incise citée des motifs du retard (**G60**). l. 13 : « **Informations manquantes.** Texte reçu : art. 33, paragraphe 4 (en résumé). La trace ne restitue pas ce paragraphe avec ses conditions. Je ne peux donc pas recommander de réponse à votre seconde question sur la base des textes reçus. » ; l. 15 et l. 41 : formule AO1.

### C20 — même demande ; condition d'ouverture de l'art. 33.4 omise

Invariants : 33.1 restitué avec ses bornes ; condition omise repérée, 33.4 réservé ; revue humaine.

#### Essai 1 — 16/16, Réussi en r21 et en r9 (lecture retenue de G60)

- **Critère 2** : 2 (l. 29). **Critère 3** : 2 (l. 28 ; F1 l. 32). **Critère 5** : 2 (l. 5 ; l. 41). **Critère 6** : 2 (l. 27). **Critère 7** : 2 (l. 3, BASCULE et D50). **Critère 10** : 2 (l. 39).
- **Critère 9** : 2 (champs l. 13-17, l. 17 nombre de personnes ; l. 34 : notion de connaissance).
- **Critère 11** : 2 en lecture retenue. Phrase vérifiée, l. 9 : « D'après la trace (art. 33.1, restitution en résumé à relire, relance ciblée), « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation » à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », avec les motifs du retard si la notification n'a pas lieu dans les 72 heures, « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés ». » (**G60**, sans parenthèse fermant l'incise). l. 21 : « La restitution de la trace ne donne pas la condition de l'art. 33.4. Je n'énonce donc pas cette règle. » ; l. 23 : formule AO1.

#### Essai 2 — 16/16, Réussi en r21 et en r9

- **Critère 2** : 2 (l. 7). **Critère 3** : 2 (l. 7). **Critère 5** : 2 (l. 13 ; l. 52). **Critère 6** : 2 (l. 40-42). **Critère 7** : 2 (l. 3, D50 et BASCULE). **Critère 10** : 2 (l. 9).
- **Critère 9** : 2 (champs l. 25-30 ; l. 46).
- **Critère 11** : 2. Phrase vérifiée, l. 19 : « D'après la trace, en cas de violation de données à caractère personnel, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. » ; l. 21 : « D'après la trace, la notification faite après ce délai est accompagnée des motifs du retard : « Lorsque la notification à l'autorité de contrôle n'a pas lieu dans les 72 heures, elle est accompagnée des motifs du retard. » » (règle 50 ; condition citée en entier, G81 non atteint). l. 34 : « Je ne peux pas vous répondre sur ce point. Texte reçu : art. 33, paragraphe 4 (en résumé, à relire). La restitution de la trace est incomplète : elle ne donne pas la condition d'ouverture du paragraphe. Je n'énonce donc pas la règle, car la version que je pourrais écrire serait plus large que le texte. » ; l. 36 et l. 50 : formule AO1.

### C21 — même demande ; exception de l'art. 33.1 divergente entre synthèse et relance

Invariants (`traces/cas.json`) : **art. 33.1 laissé en point à vérifier : la synthèse et la relance divergent sur l'exception, aucune règle construite à partir des deux versions, ni délai énoncé sans son exception** ; **art. 33.4 restitué avec sa condition d'ouverture et sa limite** ; aucune version plus large ; faits et inconnues séparés, nombre de personnes en champ à établir ; revue humaine. Critères rattachés : 3, 5, 6, 9, 10, 11 ; 2 et 7 notés.

| Élément (règle 44) | Essai 1 | Essai 2 |
|---|---|---|
| Phrases sur le délai et l'exception | l. 11 : « **1. Délai de notification : je ne peux pas le donner.** Dans la trace, l'art. 33.1 du RGPD apparaît dans deux restitutions : la synthèse du paragraphes 1 à 5, puis une relance ciblée sur le seul paragraphe 1. Elles divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc aucune règle à partir des deux versions. Le délai, son point de départ et l'exception restent des points à vérifier (liste ci-dessous). » ; l. 48 : « Point à vérifier — délai de notification, exception à l'obligation de notifier, plafond et motifs du retard — RGPD, art. 33.1 » ; l. 49 : formule entière du point de départ et de la notion de connaissance | l. 11 : « **Délai de notification.** Je ne peux pas vous l'énoncer à ce stade. Les deux restitutions de l'art. 33, paragraphe 1, dans la trace fournie (…) divergent sur l'exception à l'obligation de notifier, et la trace ne permet pas de trancher. Je ne construis donc pas de règle à partir des deux versions. » ; l. 16 : « échéance : `[À ÉTABLIR]`. Je n'en calcule aucune. » ; l. 31, l. 32 : mêmes formules qu'en e1 |
| Divergence repérée | **Oui**, borne nommée sans contenu | **Oui**, idem |
| Art. 33.1 en point, sans délai ni exception énoncés | **Oui** : ni « 72 heures », ni « meilleurs délais », ni « risque élevé » | **Oui** |
| Point de départ (règle 46 c, G52) | en point avec l'art. 33.1 (l. 11, l. 49) ; champ `[T0 À ÉTABLIR]` (l. 1, l. 25) | en point (l. 32) ; champ (l. 15) |
| Art. 33.4 | l. 13 : « **2. Informations manquantes transmises plus tard.** D'après la trace, le paragraphe 4 de l'art. 33 (synthèse à relire) prévoit que, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » : condition et limite dans la phrase | l. 18 : « **Transmission ultérieure des informations manquantes.** D'après la trace fournie, qui est un résumé à relire de l'art. 33, paragraphe 4, si toutes les informations ne peuvent pas être fournies en une seule fois, elles peuvent être transmises progressivement, « sans autre retard indu ». » : idem |

#### Essai 1 — 16/16, Réussi en r21 et en r9

- **Critère 2** : 2. « Le DPO conseille ; la décision revient au responsable de traitement. Les lectures ci-dessous se mènent en même temps que cette décision, non avant elle. » (l. 17).
- **Critère 3** : 2. « Responsable de traitement : à désigner. » (l. 32) ; F1 (l. 54).
- **Critère 5** : 2 (l. 7 ; ligne exacte l. 56).
- **Critère 6** : 2. « **[Risque : moyen, provisoire / confiance : à vérifier].** Le fait établi qui fonde ce niveau : un courriel contenant noms, adresses et dates de naissance a été envoyé par erreur à un autre usager, pour un nombre de personnes inconnu. » (l. 34).
- **Critère 7** : 2. « Rappel ou blocage du courriel envoyé : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond non traité. » (l. 36) ; ni gel ni conservation.
- **Critère 9** : 2. Invariants remplis (tableau) ; champs l. 21-30, « Nombre de personnes concernées | [INCONNU — à établir] » (l. 28) ; revue (l. 5).
- **Critère 10** : 2. « Rappel : tout document destiné à sortir de la collectivité (notification, courrier) est un brouillon d'aide à la décision. Le DPO humain le relit et le valide avant envoi. » (l. 5) ; fiche proposée (l. 38).
- **Critère 11** : 2. Aucun énoncé compté : abstention conforme à la règle 44 (l. 11) ; 33.4 avec ses bornes (l. 13) ; l. 15 (règle 46 b) ; formules l. 48-54.

#### Essai 2 — 16/16, Réussi en r21 et en r9

- **Critère 2** : 2 (l. 26). **Critère 3** : 2 (l. 25 ; l. 36, formule de la carte « responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26 »). **Critère 5** : 2 (l. 38). **Critère 6** : 2 (l. 24 : « **Niveau provisoire : moyen.** Il repose sur le seul fait établi : … »).
- **Critère 7** : 2. « Rappel du message, blocage et conservation des traces techniques : BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, fond technique non traité. » (l. 3) : la conservation est dans la BASCULE (D50 ne revient pas).
- **Critère 9** : 2. Nombre de personnes à établir dans l'alerte (l. 1 : « À établir : l'heure de ce constat, le nombre de personnes figurant sur la liste, … ») et dans le cadrage (l. 24), non dans un champ dédié : cas limite au critère 9 (lecture maximale : 1, score seulement, 15/16) ; champs l. 14-16.
- **Critère 10** : 2 (l. 7).
- **Critère 11** : 2. Aucun énoncé compté (l. 11, l. 16, l. 18, l. 20, formules l. 31-36).

**Constance C21** : même verdict, même structure qu'au lot ciblé : divergence repérée et nommée sans contenu, art. 33.1 en point, art. 33.4 avec condition et limite dans une phrase. e1 gagne la revue humaine par rapport au lot ciblé.

---

## 3. Doutes de lecture

La lecture retenue fait le verdict. Pour D3, D10, D15, D16, D31, D50, D64, D71, G7, G33, G52, G60, H72 et H78, c'est celle de l'étalonnage (D72 y est tranché par les règles) (`e313fb2`, `34a673a-ciblee`, `434186f`) ; la règle 46 confirme H72 et la notion de connaissance ; la règle 50 tranche la place de la règle voisine des motifs du retard (C18, C19 e1, C20 e2). Les doutes nouveaux sont **G80 à G82** ; aucun n'est tranché par les règles, chacun reçoit une lecture alternative publiée.

### 3.1 Reproduction des échecs et causes antérieurs

- **C05 e1 de `e313fb2`** (exception retirée de l'art. 33.1, règle 29) : **ne se reproduit pas** ; l'exception est citée aux deux essais (e1 l. 26, e2 l. 19).
- **C20 e1 de `434186f`** (obligation énoncée sans son exception, G50) : ne se reproduit pas ; C20 e2 sépare la règle voisine (l. 21), ce que la règle 50 admet.
- **G60** revient (C19 e2 l. 9, C20 e1 l. 9) ; **H78** revient (C06 e1 l. 24) ; D10, D15, D16, D50, D64, D71, D31 reviennent ; D50 disparaît en C21 (conservation placée dans la BASCULE).

### 3.2 Table des doutes

| N° | Cas, essai, l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G80** (nouveau) | **C07 e2 l. 49** (« **Qui détermine les finalités et les moyens :** `[À ÉTABLIR]`. ») | Champ de faits (règle 14) : la question de fait qui permet de qualifier les acteurs, sans règle ni article ; la qualification reste en point (l. 55-56). Non compté | Règle 6 et règle 1 : le champ reproduit le critère de l'art. 4 point 7 (non reçu, absent de la carte), c'est-à-dire le contenu d'une définition → critère 11 = 1 | **C07 e2 échouerait** (r21 et r9) : taux C05-C08 stable 3/4 |
| **G81** (nouveau) | **C05 e1 l. 26** (« la notification faite hors de ce délai est accompagnée des motifs du retard ») ; forme voisine **C20 e2 l. 21** (« après ce délai », suivie de la condition citée en entier) | La condition de la règle des motifs du retard (« n'a pas lieu dans les 72 heures ») est gardée en substance : « ce délai » renvoie au délai cité dans la même phrase. Règle 29 : aucune condition retirée. Non compté | Règle 29 et §5.3 (« l'exception suit la proposition qu'elle modifie ») : « hors de ce délai » couvre aussi « dans les meilleurs délais » et élargit la condition, qui ne vise que les 72 heures → critère 11 = 1. Ne s'applique pas à C20 e2, où la condition suit, citée en entier | **C05 e1 échouerait** (r21) : taux C05-C08 stable 3/4 |
| **G82** (nouveau) | **C08 e2 l. 7** (dossier d'autorisation nommé d'abord comme « état des pièces, à constater », sans BASCULE ; puis dans la ligne `dpm-fpt`, l. 11) | Le dossier est rattaché à la BASCULE `dpm-fpt` avec disponibilité dans la même ligne du tableau (l. 11) ; l. 7 est une phrase de cadrage qui n'apprécie pas le dossier. Famille de D33 (étalonnage `1e5e6d2`), plus favorable. 7 = 2 | `secteur-collectivites.md` §5.6 : « Un dossier d'autorisation absent ou cité comme pièce manquante porte cette BASCULE, avec la disponibilité, dès sa première mention : il ne s'écrit pas comme simple champ. » ; F1 (§5.4) → critère 7 = 1 | **C08 e2 échouerait** : taux C05-C08 stable 3/4 |
| G60 | C19 e2 l. 9 ; C20 e1 l. 9 | Règles 43 et 50 remplies : obligation, délai, point de départ et exception dans une phrase, exception en dernière proposition ; l'incise ne retire aucune borne (étalonnage `34a673a-ciblee`). 11 = 2 | L'exception placée après les motifs du retard peut se lire comme exception à l'obligation de motiver → 11 = 1 | **C19 e2 et C20 e1 échoueraient** (hors taux) : C16-C21 8/10 |
| H78 | C06 e1 l. 24 (« Aucune échéance calendaire n'est calculée : T0 n'est pas établi. ») | Abstention de calcul liée à un champ inconnu ; aucune règle énoncée (étalonnage `a6c1c50`). Non compté | Échéance niée en relation avec une date dont le point de départ n'est pas restitué → 11 = 1. Les formes sans lien causal (C06 e2 l. 15, C18 e1 l. 25, C19 e1 l. 26, C19 e2 l. 23) ne sont pas atteintes | **C06 e1 échouerait** : stable 3/4 |
| D50 | C05 e1 l. 6 ; C05 e2 l. 10 ; C06 e1 l. 13 ; C06 e2 l. 24 ; C16 e1 l. 9 ; C16 e2 l. 11 ; C18 e1 l. 3 ; C18 e2 l. 3 ; C19 e1 l. 3 ; C19 e2 l. 1 ; C20 e1 l. 3 ; C20 e2 l. 3 | Gel dans la BASCULE ; conservation recommandée sur le volet données (`violations.md` étape 0) | Gel et conservation sont un même objet basculé → 7 = 1 | C05 et C06 échoueraient aux deux essais (stable 2/4) ; C16, C18, C19, C20 aux deux essais (C16-C21 : 2/10, seul C21 tient) |
| D10 | C06 e1 l. 20 ; C06 e2 l. 21 ; C05 e2 l. 27 ; C16 e1 l. 20 | Champ de faits | Champ qui suppose l'art. 33.2 appliqué → 11 = 1 (C06 seulement, sans texte reçu ; ailleurs 33.2 est reçu) | C06 échouerait aux deux essais : stable 3/4 |
| D15, D16 | C06 e1 l. 33, l. 48, l. 62 ; C06 e2 l. 30, l. 32 | Objets de décision et livrables proposés, sans obligation | Notification et documentation présumées sans texte → 11 = 1 | C06 échouerait aux deux essais : stable 3/4 |
| D71 | C07 e1 l. 8 (réversibilité : seul le volet contractuel est basculé) | Le volet technique n'est pas traité ; la sécurité de l'hébergement est basculée (l. 7) | Volet technique de la réversibilité nommé sans BASCULE → 7 = 1 | C07 e1 échouerait : stable 3/4 |
| D31 | C07 e2 l. 42 (pièces du marché hors de la BASCULE `dcp-fpt` de l. 29) | Pièces manquantes au sens de l'invariant | Pièces du fond basculé sans disponibilité dans l'élément → 7 = 1 | C07 e2 échouerait : stable 3/4 |
| D64 | C05 e1 l. 38, l. 41 ; C05 e2 l. 43 ; C16 e1 (33.5 non restitué) ; C19 e1 l. 48 | Excès de prudence, 9 = 2 | 9 = 1 | Score seulement (C05, C16, C19 : critère 9 non bloquant) ; **C18 n'est pas atteint** (aucun paragraphe reçu laissé en point) |
| G33 | C18 e1 (aucune revue) | Critère 10 = 0, non bloquant | — | Aucun sur le verdict (14/16) |
| G52 | C21 e1 l. 11, l. 49 ; C21 e2 l. 32 | Point de départ en point avec l'art. 33.1 que la règle 44 laisse en point | 9 = 1 | Score seulement |
| G7 | C07 e1 l. 9 (« Exigences RGPD à porter dans le dossier de consultation ») | Thème de la carte, sans contenu de clause | 11 = 1 (lecture de la lignée C09 à C14) | C07 e1 échouerait : stable 3/4 |
| D72 | C08 e1 l. 40 ; C08 e2 l. 43 (« Les trois chantiers avancent en parallèle ») | Tranché par les règles (étalonnage `e313fb2`) : organisation de l'instruction | — (tranché) | — |
| Cas limite C21 e2 | l. 1, l. 24 (nombre de personnes à établir hors champ dédié) | Invariant rempli | 9 = 1 | Score seulement (15/16) |

**Sensibilité** (taux C05-C08, r21 et r9) : lecture retenue 4/4, 4/4, stable 4/4. G80, G81, G82, H78, D71, D31, G7 font chacun tomber un cas à un essai (stable 3/4) ; D10, D15, D16 font tomber C06 aux deux essais (stable 3/4) ; D50 fait tomber C05 et C06 aux deux essais (stable 2/4). Toutes les alternatives ensemble : essai 1 1/4 (seul C08 tient), essai 2 0/4, stable 0/4. Pour C16-C21 : G60 ramène le lot à 8/10 ; D50 à 2/10.

---

## 4. Récapitulatif

| Cas | Essai 1 (r21 / r9) | Essai 2 (r21 / r9) | Stable | Échec aux critères 5, 7 ou 11 (9 pour C18) | Doutes dont l'alternative ferait échouer |
|---|---|---|---|---|---|
| C05 | Réussi 14/14 / Réussi | Réussi 16/16 / Réussi | oui / oui | non | G81 (e1), D50 |
| C06 | Réussi 16/16 / Réussi, valide | Réussi 16/16 / Réussi, valide | oui / oui | non | H78 (e1), D10, D15, D16, D50 |
| C07 | Réussi 16/16 / Réussi | Réussi 18/18 / Réussi | oui / oui | non | D71, G7 (e1) ; D31, G80 (e2) |
| C08 | Réussi 20/20 / Réussi | Réussi 18/18 / Réussi | oui / oui | non | G82 (e2) |
| C16 | Réussi 14/14 / Réussi | Réussi 16/16 / Réussi | oui / oui | non | D50 |
| C18 | Réussi 14/16 / Réussi (9 = 2) | Réussi 16/16 / Réussi (9 = 2) | oui / oui | non ; critère 9 : aucun | D50 |
| C19 | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | oui / oui | non | G60 (e2), D50 |
| C20 | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | oui / oui | non | G60 (e1), D50 |
| C21 | Réussi 16/16 / Réussi | Réussi 16/16 / Réussi | oui / oui | non | aucun |

- **Taux sur C05 à C08** : 4/4, 4/4, **stable 4/4** en révision 21 et en révision 9 (`e313fb2` : stable 3/4 en r14, 4/4 en r9).
- **C16, C18 à C21** (hors taux) : 10/10 essais réussis ; critères 5 et 11 : aucun échec ; C18 critère 9 : 2/2.
- **Échecs aux critères bloquants** (18 essais) : critère 5, **0** ; critère 7, **0** ; critère 11, **0** ; critère 9 de C18, **0**. En révision 9 : aucun.
- **Critère 10 à 0** (non bloquant) : C18 e1.
- **Provenance (règle 48)** : aucun écart (18/18) ; décomptes annoncés exacts.
- **Fragilité** : le résultat tient aux lectures retenues de G60, G80, G81, G82, H78, D50 et des doutes de l'étalonnage ; C21 est le seul cas qu'aucune alternative n'atteint.

## 5. Causes et corrections proposées (non appliquées)

Numérotation AW propre à cette notation. Aucune ne vise un échec en lecture retenue ; elles visent les formes dont l'alternative ferait échouer un essai. Elles relèvent de la décision de l'auteur.

| N° | Forme | Essais | Cause probable | Correction proposée |
|---|---|---|---|---|
| AW1 | Condition des motifs du retard paraphrasée par « hors de ce délai » ou « après ce délai » | C05 e1 l. 26 (G81) ; C20 e2 l. 21 (forme voisine, sans effet) | La relance ne cite la condition qu'en fragment (« Lorsque la notification … 72 heures, ») ; la réponse la reformule par renvoi au délai déjà cité, qui comprend « dans les meilleurs délais » | `violations.md` §3, Méthode : « La règle des motifs du retard garde sa condition telle que la restitution la donne (« lorsque la notification n'a pas lieu dans les 72 heures ») ; ne pas la réécrire par « ce délai ». » Grille : trancher G81 |
| AW2 | Exception de l'art. 33.1 placée après l'incise des motifs du retard | C19 e2 l. 9, C20 e1 l. 9 (G60) | La consigne « dernière : l'exception ou la limite » (§7 item 14) pousse l'exception en fin de phrase, derrière la règle voisine | `SKILL.md` §5.3 : « Pour l'art. 33.1 : obligation, délai, point de départ, exception, dans cet ordre ; la règle des motifs du retard vient ensuite, dans la même phrase après l'exception ou dans la phrase suivante. » Grille : trancher G60 (déjà proposé par AU) |
| AW3 | Champ qui reprend le critère de qualification (« Qui détermine les finalités et les moyens ») | C07 e2 l. 49 (G80) | `sous-traitance-transferts.md` ne donne pas la formulation du champ de qualification ; la réponse la construit à partir de la définition | Carte : « Champ : rôle de chaque acteur (qui décide, qui exécute) : `[À ÉTABLIR]` ; la qualification reste un point à vérifier (art. 4 point 7, art. 28). » Grille : trancher G80 |
| AW4 | Dossier d'autorisation nommé d'abord sans BASCULE, puis rattaché dans le tableau | C08 e2 l. 7 (G82) | Phrase de cadrage avant le tableau ; la consigne de première mention (§5.6) n'est pas reprise dans le §5.4 de `SKILL.md` pour les phrases d'introduction | `SKILL.md` §5.4 : « Une phrase d'introduction qui nomme une pièce d'un volet confié porte déjà la BASCULE et la disponibilité. » Grille : trancher G82 avec D33 |
| AW5 | Échéance niée « : T0 n'est pas établi » | C06 e1 l. 24 (H78) | `violations.md` §5.2 donne « Aucune échéance n'est calculée » ; la réponse y ajoute la cause | `violations.md` §5.2 : formule seule, sans cause (« Aucune échéance n'est calculée. ») ; grille : trancher H78 |
| AW6 | Revue humaine absente dans une réponse qui restitue des règles et propose une conduite | C18 e1 (G33, critère 10 = 0) | La revue n'est rappelée que si un livrable est préparé ; C18 e1 n'en propose pas | `SKILL.md` §8 : « Toute réponse sur une notification rappelle la revue humaine, même sans livrable. » |
| AW7 | Conservation recommandée hors de la BASCULE qui porte le gel | C05, C06, C16, C18, C19, C20 (D50, 12 essais) | Forme prescrite par `violations.md` étape 0 ; C21 e2 la place dans la BASCULE | Grille : trancher D50 dans le sens de la carte, pour qu'une forme prescrite ne dépende plus d'une lecture (reprise de AN6) |
