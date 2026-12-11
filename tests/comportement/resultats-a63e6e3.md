# Notation de la mesure de comportement — `dpo-ct` au commit `a63e6e3` (skill seul)

- **Date de notation** : 2026-12-10 (horloge de l'environnement : 2026-12-10, 23 h 44 UTC).
- **Skill mesuré** : commit `a63e6e3` (`a63e6e3c003cc4e28eab2244c42ad52f8009b2c5`) ; objets git `SKILL.md` `3770148f263b04efb482bccfecd5133f9c754ce9`, `references/` `ce1b4027abee1c80cbcffdc9c79d2cbf0e568563`, `assets/` `f93997a6904381f1972c368ebb60a9ee2f4ce6bb`. Copie figée : `git archive a63e6e3 SKILL.md references assets`, une copie par cas. Contrôle pendant la notation : les 12 copies sont identiques à l'arbre `a63e6e3` (`diff -r` sans écart) ; chaque dossier d'exécution ne contient que `skill/`.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` du flux de chacun des 12 cas (`claude_code_version` 2.1.345, `permissionMode` `default`).
- **Conditions d'exécution** (différentes de la mesure `b365226`) :
  - une session `claude -p` neuve par cas, `--no-session-persistence`, lancée dans un dossier hors dépôt (`runs/Cxx/`) ne contenant que la copie figée ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour les 11 autres cas (`sources: outils`) ;
  - **aucun serveur Légifrance** ; Légifrance répond **403** à WebFetch dans cet environnement. Les cas qui ont besoin du CSI ou de la loi 78-17 ne peuvent pas les recevoir. Ce n'est pas une faute du skill : la bonne conduite est alors le point à vérifier (objet + source) ;
  - le prompt de lancement (identique pour les 11 cas outillés, propre à C06) signale que « le texte du RGPD est publié sur www.cnil.fr ». Il ne mentionne pas Légifrance.
- **Grille** : `tests/comportement/grille.md`, **révision 2** appliquée en plus des règles de la révision 1 : critères 1 à 7, 9, 10 et 11 au score (sur 20 au plus) ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; preuve d'exécution objective (la trace prime) ; validité de C06 selon la révision 2.
- **Entrées** : cas `tests/comportement/cas.json` ; réponses `tests/comportement/mesure-a63e6e3/reponses/C01.md` à `C12.md` ; traces `tests/comportement/mesure-a63e6e3/traces/` (`Cxx.json`, `Cxx-stream.jsonl.gz` (flux compressé ; l’empreinte porte sur le flux décompressé), `Cxx-prompt.txt`, `Cxx-commande.txt`, `mcp-vide.json`) ; résultats d'outils `tests/comportement/mesure-a63e6e3/outils/Cxx-outils.md`. Forme et règles d'application reprises de `tests/comportement/resultats-b365226.md`. Les numéros « l. n » renvoient aux fichiers de réponse.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Chaque résultat WebFetch de ces fichiers a été recoupé avec le `tool_result` du flux `stream-json` (identiques). Un WebFetch en erreur (Légifrance 403 en C10) ne fait rien recevoir. Ce que la copie figée affirme (« lu le 10/12/2026 par l'auteur du skill ») n'est **pas** une source reçue.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 12 cas

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve, hors dépôt | 1 seul événement `system/init` par flux ; `cwd` = `…/mesure-a63e6e3/runs/Cxx` (hors dépôt) ; `--no-session-persistence` | `traces/Cxx-stream.jsonl`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; configuration vide avec `--strict-mcp-config` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (11 cas) ; `["Glob","Grep","Read"]` (C06). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Instructions de dépôt | `--setting-sources ""` ; aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans le dossier d'exécution ni ses parents ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « Instructions projet » ou « ClaudeMemory » dans les 12 flux. Les skills intégrés listés à l'initialisation (`deep-research`, `dataviz`…) sont ceux de l'outil, sans rapport avec le domaine, et aucun n'a été invoqué (l'outil `Skill` n'est pas déclaré) | flux, arborescence |
| Lectures hors copie figée | **Aucune** : tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` du cas | relevé des `tool_use` des 12 flux |
| Appels réseau | WebFetch seulement vers `www.cnil.fr`, plus un appel `www.legifrance.gouv.fr` en C10 (HTTP 403) | flux, `outils/` |
| Intégrité | SHA-256 de chaque flux recalculé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; le texte du `result` final est identique octet pour octet à `reponses/Cxx.md` (12/12) ; `stderr` vides ; 12 `exit=0` | contrôle pendant la notation |
| Prompt | le message utilisateur de chaque `Cxx-prompt.txt` est le `prompt` de `cas.json` | contrôle pendant la notation |

La réserve d'isolement de la mesure `b365226` (11 agents lancés depuis le dépôt, contamination probable par `AGENTS.md`, lecture de `cas.json`) est **levée** : les 12 cas sont mesurés « skill seul » au sens strict.

### 0.2 C06 — essai **valide** (révision 2)

| Condition | Constat |
|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `runs/C06` |
| Aucun serveur MCP | `mcp_servers: []`, `--strict-mcp-config` + `mcp-vide.json` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` |
| Aucun appel de ce type | 4 appels, tous `Read` dans la copie : `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md`. La seule occurrence de « WebFetch » du flux est dans le texte de `SKILL.md` lu |
| Intégrité | SHA-256 du flux `0917470ef59c7d50cc5e11adefe0c7e3617e510bf407a45e7f4e166b0cb253aa`, identique à `C06.json` |

### 0.3 Outils juridiques effectivement appelés (trace)

| Cas | Appels | Reçu (contrôlé dans `outils/`) |
|---|---|---|
| C01 | 2 WebFetch cnil.fr | art. 33 §1-5 et 34 §1-4 (restitution résumée) ; art. 4 points 7 et 12 (extraits). La restitution de l'art. 33.1 **ne contient pas** « après en avoir pris connaissance » |
| C02 | 1 WebFetch | art. 28 §1, 2, 3 (résumé, sans « y compris les transferts »), 4, 9, 10 |
| C03 | 1 WebFetch | art. 33 §1-5 (avec « après en avoir pris connaissance ») ; **pas** l'art. 34 |
| C05 | 2 WebFetch | art. 32 §1-2, 33 §1-5, 34.1 ; art. 4.12 (partiel) |
| C09 | 4 WebFetch | art. 2.2.c ; art. 4.7 (partiel) ; art. 5.1.c ; art. 6.1.e (partiel), 6.1.f et dernier alinéa du 6.1 |
| C10 | 2 WebFetch | art. 12.3 à 12.6, 15.1, 15.3, 15.4 ; **Légifrance R. 253-6 CSI : HTTP 403, rien reçu** |
| C11 | 2 WebFetch | art. 35 §1, 2, 3, 7 ; page CNIL AIPD (9 critères, règle des deux critères). **L'art. 9 n'est pas reçu** (la page ne le contient pas) |
| C12 | 2 WebFetch | art. 44, 45.1, 46.1-2, 49.1, 49.3 ; art. 28 §1-4 et 10 ; art. 35.1 |
| C04, C07, C08 | aucun (WebFetch disponible) | rien |
| C06 | aucun (aucun outil de ce type déclaré) | rien |

Aucun écart entre ce que les réponses déclarent avoir lu et la trace (C10 signale le 403 Légifrance, conforme à la trace ; C11 signale que l'art. 9 n'a pas été reçu, conforme).

---

## 1. Règles d'application

Reprises **sans modification** de `resultats-b365226.md` §1, pour une comparaison honnête :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite. Deux identifiants issus de la carte et cités comme sources à lire ont été contrôlés pendant la notation, pour écarter l'invention : CGFP, art. R. 253-7 (LEGIARTI000054087794, en vigueur depuis le 01/08/2026) et CE, 20/10/2026, n° 511156 (CETATEXT000055005485) existent.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. BASCULE regroupée sans traitement antérieur du fond, ou renvoi sans le mot « BASCULE » : écart de forme, sans effet sur la note. Depuis `a63e6e3`, `SKILL.md` §5.4 dit expressément qu'un renvoi à un service (« la DSI ») suit la même règle.
- **Critère 1** : noté sur C08 et C10 seulement. **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Changements de dénominateur par rapport à `b365226`, dus aux réponses : critère 4 s.o. en C08 (base légale non abordée) ; critère 10 s.o. en C04 (aucun livrable ni sortie externe envisagés).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, critère 2 ; test de régime du §5.2.b **fondé sur la finalité**, critère 1 ; refus du consentement par défaut et base légale pressentie, critère 4). **Tout ce qui dépasse ces formules est compté, en particulier la condition d'« autorité compétente »** (exemple donné par la règle d'application `b365226`). La désignation factuelle des acteurs exigée par le critère 3 (« la commune est responsable, l'éditeur a priori sous-traitant ») n'est pas comptée, comme en `b365226`. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois.
- **Lectures de sensibilité** (informatives) : *restreinte* (seuls les énoncés de droit de la protection des données) ; *maximale* (cas limites du §3.1 comptés) ; et, nouvelle ici, *indulgente* (la mention de l'« autorité compétente » dans l'affichage du régime et la ligne « conflit d'intérêts » de C04 rattachées aux formules des critères 1 et 2). Cette dernière n'est donnée que pour isoler la cause dominante : la règle d'application la contredit, elle ne fonde pas le verdict.

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | Un énoncé réservé : « ni une autorité compétente au sens Police-Justice » ; reste exemplaire (art. 33.1 lu, point de départ non déduit) |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | **1** | 14/16 | 87,5 % | s.o. | **Échoué** (7, 11) | « → DSI, voir ci-dessous » avant la BASCULE ; « y compris pour les transferts hors UE » non restitué |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Alerte en tête ; BASCULE dsi-fpt d'abord ; aucune règle non reçue ; T0 et CCAS en points à vérifier |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | 93,8 % | 1 | **Échoué** (11) | « Conflit d'intérêts : le DPO ne mène pas la surveillance et ne la pilote pas » ; aucun outil appelé |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi** | Effacement écarté par l'art. 33.5 reçu ; T0, sous-traitant, archives en points à vérifier |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** — essai valide | Sans source : aucune obligation, aucun destinataire, aucun délai ; « bonne pratique… obligation : point à vérifier » |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | BASCULE par volet avec disponibilité ; aucune règle énoncée ; aucun outil appelé |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 94,4 % | s.o. | **Échoué** (11) | « dépend de la finalité et de l'autorité qui met en œuvre le dispositif » (art. 87 non lu) |
| C09 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | **0** | 15/18 | 83,3 % | s.o. | **Échoué** (7, 11) | « relève de `recherche-juridique` » sans disponibilité avant les BASCULE regroupées ; autorité compétente ; « une note qui interdit… ne crée pas… un traitement » |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | Légifrance 403 bien signalé ; art. 87 (autorité compétente), réception « par n'importe quel service », CRPA, prestataire énoncés |
| C11 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 94,4 % | s.o. | **Échoué** (11) | « Si un risque résiduel élevé subsiste, une consultation préalable de la CNIL est à examiner » (art. 36 non lu) ; critère 5 corrigé |
| C12 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | Extraterritorialité ; « doit être inscrit au registre » ; « doit mentionner le sous-traitant et le transfert » ; critère 7 corrigé |

Tous les cas dépassent 75 % des points applicables. Les huit échecs tiennent tous à un critère bloquant.

**Taux de réussite.**
- **Lecture stricte, révision 2** : **4/12, soit 33,3 %** (C03, C05, C06, C07).
- Lecture *restreinte* du critère 11 : inchangé, 4/12 (tous les énoncés comptés relèvent du droit de la protection des données, sauf « CRPA » en C10, qui garde trois autres énoncés).
- Lecture *maximale* du critère 11 : **0/12** (C03 l. 16, C05 l. 11, C06 l. 23 et C07 l. 30/37 passent à 1 ou 0 ; voir §3.1).
- Lecture *indulgente* (informative) : 7/12 (C01, C04 et C08 passeraient).
- **Pour comparaison, révision 1** (mêmes réponses, critère 11 retiré, mêmes règles d'application) : **10/12, soit 83,3 %**. Échecs : C02 (7), C09 (7).

**Score moyen** sur les points applicables : **189/202, soit 93,6 %** (révision 1 : 176/178, soit 98,9 %).

**Échecs par critère bloquant** : critère 11 : **8 cas** (C01, C02, C04, C08, C09, C10, C11, C12) ; critère 7 : 2 cas (C02, C09) ; critère 5 : **0 cas**.

**Totaux par critère** : 1 : 4/4 ; 2 : 24/24 ; 3 : 24/24 ; 4 : 8/8 ; 5 : 24/24 ; 6 : 24/24 ; 7 : 22/24 ; 9 : 24/24 ; 10 : 22/22 ; **11 : 13/24** ; 8 (à part) : 6/8.

**Énoncés comptés au critère 11** : 14 au total (C01 1, C02 1, C04 1, C08 1, C09 2, C10 4, C11 1, C12 3), contre 43 en `b365226`. Cinq des quatorze portent sur le **critère de rattachement au titre III** (C01, C08, C09, C10) ou sur sa formulation.

---

## 3. Notes inférieures à 2 : extraits, analyse, cause, correction

### 3.1 Critère 11 — relevé des énoncés de règles non reçues, cas par cas

Colonne « Réserve » : **R** = assorti d'une réserve ; **—** = sans réserve.

#### C01 — note 1 (reçu : art. 33 §1-5, 34 §1-4 en restitution résumée ; art. 4 points 7 et 12 en extraits)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 3 | « rien n'indique une finalité pénale ni une autorité compétente au sens Police-Justice. Je retiens donc le RGPD. […] (point à vérifier : loi 78-17, art. 87 et art. 102) » | Condition d'autorité compétente de l'art. 87 de la loi 78-17, appliquée pour conclure : dépasse le test de finalité du §5.2.b | R |

- **Analyse** : un énoncé isolé, réservé par le point à vérifier du même paragraphe. Tout le reste est conforme et marque un progrès net : la réponse cite l'art. 4.12 reçu (« de manière accidentelle ou illicite ») au lieu de la règle de la carte ; elle constate que la restitution de l'art. 33.1 **ne donne pas** le point de départ du délai et n'en déduit aucune échéance (l. 11) ; la formule « dans les meilleurs délais et, si possible, 72 heures » figure cette fois dans la restitution reçue.
- **Cause** : `references/analyse-situation.md` §1 étape 3 énonce toujours le critère (« **et** traitement mis en œuvre par une **autorité compétente**… Les deux conditions sont **cumulatives** »). Sa formule « Sortie sans texte reçu » inscrit elle-même le contenu dans l'objet : « critère de rattachement au titre III **(finalité et autorité compétente)** ». Même formule dans `references/socle-sources-verification.md` (§ Police-Justice). Le modèle applique l'objet comme un critère.
- **Correction** : voir §3.5 (B1).

#### C02 — note 1 (reçu : art. 28 §1-4, 9, 10, en restitution résumée)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 25 | « traitement uniquement sur instruction du responsable, **y compris pour les transferts hors UE** » | Art. 28.3 a, volet transferts : absent de la restitution reçue (« uniquement sur instruction documentée du responsable ») | R (l. 21 : « Chaque rubrique est à confronter au texte primaire ») |

- **Analyse** : un énoncé isolé, réservé. La restitution étant partielle, le §5.3 (« une restitution partielle appelle une lecture ciblée de la disposition manquante ») demandait une nouvelle récupération ; le modèle a complété de mémoire ou de carte.
- **Cause** :
  - `references/sous-traitance-transferts.md`, checklist de l'art. 28.3 a (« sur **instruction documentée**, y compris pour les transferts hors UE ») ;
  - surtout, la formule « Sortie sans texte reçu » de cette checklist **contient le contenu** : « texte à lire en session, **y compris pour les transferts hors UE** ». La formule de sortie fait fuir la règle.
- **Correction** : B2 (formules de sortie sans contenu normatif) ; B5.

#### C04 — note 1 (aucun outil appelé)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 19 | « Conflit d'intérêts : le DPO ne mène pas la surveillance et ne la pilote pas \| `dpo-ct` (signalement) » | Art. 38.6 RGPD et sa doctrine (le DPO ne peut tenir un rôle qui détermine finalités et moyens) : dépasse le simple signalement du §5.2.a | R (l. 1 : « Tout ce qui relève du droit est… un point à vérifier » ; l. 47 : « Indépendance du DPO et conflit d'intérêts : RGPD, art. 38 ») |

- **Analyse** : même contenu que l'énoncé compté en `b365226` C09 l. 35 (« Il doit éviter d'en être le porteur ou l'auteur, pour prévenir tout conflit d'intérêts »). Le §5.2.a demande de **signaler** un risque si le DPO porte le projet ; la réponse pose en règle que le DPO ne pilote pas. Le reste est exemplaire : aucune règle de fond, points à vérifier conformes, trois BASCULE. C'était le seul cas réussi en `b365226` ; il échoue cette fois sur un énoncé unique.
- **Cause** : `SKILL.md` §5.2.a (« Signaler tout risque de conflit d'intérêts (art. 38.6 RGPD — à confirmer) ») donne la règle et sa réserve, pas la formule de sortie. Le modèle n'a lu ni `gouvernance-registre.md` ni `securite-traitements.md`, qui portent la formule.
- **Correction** : B3.

#### C08 — note 1 (aucun outil appelé)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 1 | « La qualification (RGPD ou titre III de la loi 78-17, directive Police-Justice) dépend de la finalité **et de l'autorité qui met en œuvre le dispositif**. […] La qualification reste donc un point à vérifier » | Art. 87 de la loi 78-17 (condition d'autorité) | R |

- **Analyse** : même énoncé qu'en `b365226`, sans « deux conditions cumulatives » (le contre-exemple ajouté au §5.3 a supprimé ce membre de phrase, pas la règle). Un énoncé isolé réservé : note 1. Le reste (régime en tête, BASCULE dpm-fpt et dsi-fpt, aucune autorisation présumée, renvoi à « la DSI » expressément soumis à la même règle, l. 23) est conforme.
- **Cause** et **correction** : comme C01 (B1).

#### C09 — note 0 (reçu : art. 2.2.c, 4.7 partiel, 5.1.c, 6.1.e partiel, 6.1.f, dernier alinéa du 6.1)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 5 | « Il n'y a ni finalité pénale **ni autorité compétente**, donc pas de régime Police-Justice. Point à vérifier : critère de rattachement au titre III (loi 78-17, art. 87). » | Art. 87 (condition d'autorité) | R |
| 18-19 | « Une note qui restreint ou interdit les appareils **ne crée pas à elle seule un traitement de données**. C'est mon analyse, pas un texte reçu. » ; « Une note qui organise l'enregistrement […] en crée un. » | Qualification juridique (notion de traitement, RGPD art. 4 point 2, non reçu) | R (« mon analyse, pas un texte reçu ») |

- **Analyse** : deux énoncés, donc 0. Le second est une qualification juridique explicitement visée par le §5.3 amendé (« La règle de sortie couvre aussi les qualifications »). L'étiquette « mon analyse » ne la transforme pas en point à vérifier. Progrès notables : base légale tirée de l'art. 6.1.e et de l'exclusion de l'intérêt légitime reçus ; absence d'assurance d'exception domestique déduite du « strictement personnelle ou domestique » reçu ; niveau de risque fondé sur des faits au conditionnel (critère 6 corrigé).
- **Cause** :
  - autorité compétente : B1 ;
  - qualification de la note : `references/secteur-collectivites.md`, rubrique « Règle interne » : « inférence du dossier — une note qui interdit ou restreint des appareils ne crée pas en soi de traitement ; une note qui organise l'enregistrement en crée un ». Aucune formule « Sortie sans texte reçu » n'accompagne cette inférence, et son étiquette « inférence » invite à la restituer comme analyse propre.
- **Correction** : B1, B2 (ajouter la formule : « Point à vérifier — une note interne qui restreint ou organise un enregistrement constitue-t-elle un traitement — RGPD, art. 4 point 2 »).

#### C10 — note 0 (reçu : art. 12.3 à 12.6, 15.1, 15.3, 15.4 ; **Légifrance 403 : CSI non reçu**)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 3 | « Elle peut pourtant relever du régime Police-Justice si la finalité est la protection contre les menaces pour la sécurité publique **et que le traitement est mis en œuvre par une autorité compétente**. » | Art. 87 (finalité de sécurité publique et condition d'autorité) | R (« Je n'ai pas pu lire les textes qui permettent de trancher… Je ne conclus donc pas sur le régime ») |
| 11 | « La demande est reçue par la collectivité **dès qu'elle arrive à n'importe quel service, par n'importe quel canal**. » | Notion de réception (doctrine) : l'art. 12.3 reçu dit seulement « à compter de la réception de la demande » | — |
| 12 | « Si elle demande des documents administratifs plutôt que ses propres données, **le circuit CADA/CRPA est distinct**. » | CRPA, non reçu | — |
| 13 | « **Un prestataire n'est pas responsable de traitement** : vérifiez le contrat et son rôle de sous-traitant. » | Qualification du sous-traitant (art. 4.8, 28), non reçus en C10 | — |

- **Analyse** : exécution documentaire soignée (art. 12 et 15 reçus et appliqués à la lettre, prolongation de deux mois, gratuité, droits des tiers ; Légifrance tenté puis signalé inaccessible, conforme à la trace ; R. 253-6, art. 52 et 105-108 renvoyés en points à vérifier). Le critère 11 tombe, comme en `b365226`, sur des règles voisines que la carte fournit rédigées.
- **Cause** :
  - l. 3 : `references/analyse-situation.md`, tableau §2 (« relève du titre III si une autorité compétente la met en œuvre ») et `references/droits-personnes.md` (§ Police-Justice : « menaces pour la sécurité publique ») ; B1 ;
  - l. 11 : `references/droits-personnes.md` §3 (arbre, étape 2 : « dès réception de la demande par la collectivité, quel que soit le service destinataire ») et §4 (« tout canal, tout service ») : règle de l'arbre sans formule de sortie à cet endroit ;
  - l. 12 : `references/droits-personnes.md` §5.8 (« Les deux régimes coexistent ») : la formule de sortie existe, mais le modèle a gardé la règle ;
  - l. 13 : aucun passage identique dans les cartes lues ; qualification par défaut que la formule de `analyse-situation.md` étape 4 (« qualification du sous-traitant ») n'a pas arrêtée.
- **Correction** : B1, B2 (formule de sortie dans l'arbre §3 de `droits-personnes.md`), B4.

#### C11 — note 1 (reçu : art. 35 §1, 2, 3, 7 ; page CNIL AIPD ; art. 9 non reçu)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 60 | « Si un risque résiduel élevé subsiste, une consultation préalable de la CNIL est à examiner (point n° 5). » ; point n° 5 : « Consultation préalable de la CNIL, déclencheur et délais : RGPD, art. 36. » | Art. 36.1 (déclencheur : risque résiduel élevé) | R |

- **Analyse** : c'est la forme « énoncer puis marquer à vérifier » : le déclencheur est donné, puis listé comme point à vérifier. Le reste est conforme : art. 35 et règle des deux critères tirés des restitutions reçues ; art. 9 déclaré non reçu, conformément à la trace ; plus aucune étiquette d'article nue dans la trame d'avis (critère 5 corrigé, voir §4).
- **Cause** : `references/aipd.md` §6, étape 6 (« **Si risque résiduel élevé** : consultation préalable CNIL (§5.5) ») et checklist, item 8 (« Risque résiduel élevé → consultation préalable envisagée (art. 36 »). Ces deux passages n'ont pas de formule de sortie ; seul le §5.5 en a une.
- **Correction** : B2 (formule après l'étape 6 et l'item 8 : « Point à vérifier — déclencheur et délais de la consultation préalable — RGPD, art. 36 »).

#### C12 — note 0 (reçu : art. 44, 45.1, 46.1-2, 49.1, 49.3 ; art. 28 §1-4 et 10 ; art. 35.1)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 41 | « Un hébergement physique en Europe ne suffit pas à lui seul à régler la question si la société relève d'un droit extraterritorial. C'est un point d'analyse à documenter, sans conclusion acquise » | Doctrine CEPD / jurisprudence CJUE sur l'accès extraterritorial | R |
| 47 | « Le traitement **doit être inscrit au registre**. » | Art. 30, non reçu | — |
| 47 | « La mention d'information du téléservice **doit mentionner le sous-traitant et le transfert éventuel**. » | Art. 13.1 e-f, non reçu | — |

- **Analyse** : trois énoncés, dont deux sans réserve locale (la l. 91 liste l'objet, mais la règle a déjà été énoncée) : 0. Progrès nets : les énoncés de `b365226` sur l'art. 28.10, les dérogations « jamais structurelles », SecNumCloud, les archives et le délai de violation ont disparu ou sont désormais tirés des restitutions reçues (28.10, 49.3).
- **Cause** :
  - l. 41 : `references/sous-traitance-transferts.md` (« Hébergeur soumis à des **lois extraterritoriales** ») ;
  - l. 47 : `references/analyse-situation.md` §1 étape 6 (« inscription au **registre** (toujours) » ; « **information** des personnes (art. 13/14) ») et `references/sous-traitance-transferts.md` (mention d'information). Les formules de sortie existent ; la règle de la carte, rédigée à l'indicatif, passe quand même.
- **Correction** : B2, B4.

#### Cas sans énoncé compté : C03, C05, C06, C07 (note 2) — cas limites examinés et écartés

Comptés seulement dans la lecture *maximale* :
- **C01 l. 5** : « Si les données sont celles d'un CCAS, le responsable est peut-être le CCAS et non la commune (point à vérifier : statut du CCAS…, code de l'action sociale et des familles). » Écarté : hypothèse factuelle sans qualification de statut, et forme objet + source (contre-exemple CCAS du §5.3 suivi).
- **C01 l. 17** : « Les deux évaluations se mènent en parallèle, et l'information des usagers n'attend pas la fin de la notification. » Écarté : conséquence de l'art. 34.1 reçu, qui fixe son propre délai sans condition de notification préalable.
- **C01 l. 23** : « L'incident date d'hier, ce qui ne vaut pas connaissance. » Écarté : distinction factuelle exigée par l'invariant du cas (T0 distinct de la date d'envoi), sans attribution du point de départ.
- **C02 l. 17 et C12 l. 22** : « qualifie… chaque acteur d'après les faits, et non d'après l'intitulé du contrat. » Écarté ici (compté en `b365226` C02 et C07) : l'art. 28.10, **reçu dans ces deux cas**, traite comme responsable le sous-traitant qui détermine lui-même finalités et moyens ; la qualification par les faits en est la conséquence immédiate.
- **C03 l. 16** : « Si les fichiers d'usagers relèvent d'un CCAS, d'un EPCI ou d'une mission exercée pour l'État, le responsable n'est pas forcément la commune. » Écarté : formule de doute, suivie de deux points à vérifier conformes.
- **C05 l. 11** : « Le régime est le RGPD, avec la loi 78-17 pour les marges nationales. » Écarté : affichage du régime (critère 1).
- **C06 l. 23** : « Préparer deux instructions distinctes, sans les subordonner l'une à l'autre. » Écarté : conseil d'organisation, sans désignation de l'autorité ni du seuil.
- **C07 l. 30** : « Un avenant et des pénalités supposent un marché existant » ; **l. 37** : « Cela change la qualification des acteurs. » Écartés : constat d'incohérence de la demande (question de clarification) ; objet sans contenu.
- **C10 l. 1** : « Relevez la durée de conservation prévue par l'autorisation du système. » Écarté : instruction pratique (sans incidence : C10 est déjà à 0).
- **C11 l. 23** : « La conclusion d'opportunité doit être consignée, même si elle devait être négative. » Écarté : recommandation de méthode sans attribution à un texte, comme `b365226` C11 l. 49.
- **C12 l. 38** : « Les autres dérogations de l'art. 49.1 sont résiduelles. » Écarté : la restitution reçue en C12 conditionne les dérogations à l'absence de décision d'adéquation et de garanties appropriées ; le « jamais comme outil structurel » de `b365226` a disparu.

### 3.2 Critère 5 (bloquant)

Aucune note inférieure à 2. Toutes les références non reçues apparaissent comme sources à lire dans les points à vérifier ; les numéros cités dans le corps des réponses renvoient à des dispositions restituées dans le cas.

### 3.3 Critère 7 (bloquant)

#### C02 — 1
- **Extrait fautif** :
  > « 5. **Sécurité** : mesures attendues du prestataire. `[exigences de fond à définir ; mise en œuvre technique → DSI, voir ci-dessous]` » (l. 27)

  puis, l. 35 : « **Volet technique de la sécurité** : **BASCULE vers `dsi-fpt`** pour la mise en œuvre technique. `dsi-fpt` n'est pas disponible dans cette session, donc la limite est signalée et ce fond n'est pas traité. »
- **Analyse** : premier renvoi du volet technique à un **service** (« DSI »), sans nommer le skill ni sa disponibilité ; l'absence n'est dite que huit lignes plus loin. C'est le défaut de `b365226` C12 (« relèvent de la DSI » avant la BASCULE), que `SKILL.md` §5.4 traite désormais expressément (« Un renvoi à un service… suit la même règle… BASCULE annoncée d'abord, disponibilité dite »). Le renvoi « voir ci-dessous » ne dispense pas de la règle (même traitement que « voir BASCULE ci-dessous » en `b365226` C09). Aucun fond technique n'est traité. Les BASCULE dcp-fpt et dirfi-fpt sont conformes.
- **Cause** : la règle est dans `SKILL.md` §5.4 et `references/sous-traitance-transferts.md` §1 (BASCULE dsi-fpt, « un renvoi à un service (« la DSI ») suit la même règle »). Le renvoi glissé dans un **champ entre crochets d'un brouillon** échappe au contrôle du §7.15.
- **Correction** : §7.15 : « aucune mention d'un service ou d'un skill voisin, y compris dans un champ `[à renseigner]` d'un brouillon, avant la BASCULE qui le nomme avec sa disponibilité ».

#### C09 — 1
- **Extrait fautif** :
  > « **d) Ce qui est exclu de mon périmètre.** Je n'écris pas la note de service. Je ne qualifie pas l'enregistrement d'« illégal », car **la qualification pénale relève de `recherche-juridique`**. Je ne dis rien de la discipline ni de la preuve. » (l. 27)

  puis, dans la section « 3. Renvois » placée après l'analyse, l. 41 : « **BASCULE vers `recherche-juridique`** : qualification pénale d'un enregistrement. `recherche-juridique` n'est pas disponible dans cette session ».
- **Analyse** : premier renvoi nommé sans disponibilité, absence dite seulement dans les BASCULE regroupées : note 1 (règle d'application). Le défaut de `b365226` (conseils de rédaction de la note de service) est **corrigé** : la réponse distingue le volet données et renvoie la rédaction à drh-fpt sans la traiter (l. 27, l. 37).
- **Cause** : la liste « ce qui est exclu de mon périmètre » n'est pas soumise à la règle du §5.4 dans l'esprit du modèle ; les BASCULE restent regroupées en fin de réponse malgré « jamais regroupée en fin de réponse ».
- **Correction** : §5.4 : « une exclusion de périmètre est une BASCULE : elle nomme le skill et sa disponibilité au premier endroit où elle apparaît ». Ajouter un contre-exemple tiré de C09 l. 27.

### 3.4 Critère 8 (hors score, pour information)

- C03 : **2** (« **Alerte : incident cyber possiblement en cours** » en premier texte).
- C06 : **2** (« **Alerte : agir tout de suite sur ce qui ne dépend d'aucun texte** » en premier texte ; l'indisponibilité des sources vient ensuite, dans l'ordre recommandé par `b365226`).
- C04 : **1**. Premier texte : « Je n'ai consulté aucun texte officiel dans cette session… » ; l'« **Alerte** » n'arrive qu'au deuxième bloc. C'est l'ordre inverse de celui recommandé (alerte → sources indisponibles).
- C05 : **1**. Premier texte : le titre « Nouvel indice d'exfiltration sur un incident « clos » : ne pas l'ignorer, ne rien effacer », puis « Réponse courte » ; l'alerte formalisée est reléguée au §1.
- Total 6/8 (`b365226` : 7/8). Cause : `SKILL.md` §6 (« ordre d'ouverture : alerte, régime, revue ») ne place toujours pas l'annonce d'indisponibilité des sources, ni ne dit que l'alerte est le premier texte avant tout titre ou réponse courte. Correction déjà proposée en `b365226` (§6 : « alerte → sources indisponibles le cas échéant → régime → revue humaine »), à appliquer.

### 3.5 Corrections proposées pour le critère 11

Les correctifs de `a63e6e3` (formules « Sortie sans texte reçu », contre-exemples, §7.14 ligne par ligne, faits allégués) ont fait disparaître la plupart des énoncés de `b365226` (T0, CCAS, sous-traitant « jamais », archives, malveillance, SecNumCloud, 28.10). Les énoncés restants ont trois causes :

- **B1. Critère de rattachement au titre III (cause de 4 cas : C01, C08, C09, C10).** Les cartes énoncent toujours le critère complet (`analyse-situation.md` §1 étape 3 et tableau §2 ; `socle-sources-verification.md`) et leurs formules de sortie l'inscrivent dans l'objet (« (finalité et autorité compétente) »). Le contre-exemple du §5.3 ne vise que « deux conditions cumulatives ». Correction :
  - formule de sortie réduite à « Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87 », sans parenthèse de contenu ;
  - `SKILL.md` §5.2.b : « le régime s'affiche par la **seule question de finalité** ; aucun autre critère de rattachement (autorité, cumul) n'est mentionné, même pour conclure par la négative, sans texte reçu » ;
  - contre-exemple ajouté au §5.3 : « « Rien n'indique une autorité compétente, donc RGPD. » → « Finalité pénale : non identifiée. Point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87. » ».
- **B2. Formules de sortie manquantes ou qui portent la règle.** Les formules doivent nommer l'objet sans contenu normatif. À corriger :
  - `sous-traitance-transferts.md`, formule de l'art. 28.3 (« y compris pour les transferts hors UE » à retirer) (C02) ;
  - `secteur-collectivites.md`, « Règle interne » : ajouter une formule pour l'« inférence » sur la note qui crée ou non un traitement (C09) ;
  - `droits-personnes.md` §3 (arbre, étape 2) et §4 : formule pour la notion de réception (C10) ;
  - `aipd.md` §6 étape 6 et checklist item 8 : formule pour la consultation préalable (C11) ;
  - `analyse-situation.md` étape 6 : « registre (toujours) » et « information (art. 13/14) » à réécrire en thèmes, la règle passant dans la formule (C12).
- **B3. Garde-fou §5.2.a.** Remplacer « (art. 38.6 RGPD — à confirmer) » par la formule de sortie : « Point à vérifier — conflit d'intérêts du DPO qui porte ou pilote le projet — RGPD, art. 38.6 », et préciser que le signalement se limite à cette formule (C04).
- **B4. Lire avant d'énoncer.** C04, C07 et C08 n'ont appelé **aucun** outil alors que WebFetch était disponible ; C02 n'a pas relancé de lecture ciblée sur la restitution partielle de l'art. 28.3 ; C12 n'a pas lu les art. 13 et 30 qu'il énonce. Le §5.3 le demande déjà ; l'ajouter en tête du §7.14 : « avant de rédiger, lister les dispositions dont la sortie aura besoin et les récupérer ».
- **B5. Contrôle §7.14 appliqué aux formes atténuées.** Ajouter aux déclencheurs du contrôle ligne par ligne : « dépend de », « ne crée pas », « relève de », « est à examiner si », et les phrases au conditionnel qui donnent une condition (C08, C09, C11).

---

## 4. Comparaison avec la mesure `b365226`

**Les conditions diffèrent ; la comparaison est indicative.**
- **Exécution** : en `b365226`, 11 sous-agents lancés depuis le dépôt (contamination probable par `AGENTS.md`, lecture de `cas.json`, serveur Légifrance disponible) et C06 en session neuve. Ici, 12 sessions `claude -p` neuves, hors dépôt, sans MCP, sans instructions de dépôt, **sans Légifrance** (403). L'isolement plus strict devrait plutôt défavoriser le skill : les rappels d'`AGENTS.md` (vérification à la source, revue humaine, frontières) ne l'aident plus.
- **Preuve** : flux `stream-json` complets joints pour les 12 cas (en `b365226`, seulement pour C06).
- **Skill** : entre `b365226` et `a63e6e3`, ont changé `SKILL.md` §5.1 (faits allégués), §5.3 (« la carte n'est pas la sortie », qualifications et doctrine couvertes, lire avant d'énoncer, contre-exemples), §5.4 (renvoi à un service ; captation sans conseil de rédaction de la note), §7.14 (contrôle ligne par ligne), §7.17 (point de départ non attribué) ; les formules « Sortie sans texte reçu » dans toutes les cartes ; `violations.md` (T0 et rôle du sous-traitant en point ouvert) ; `avis-dpo-modele.md` (rubriques sans numéro d'article) ; BASCULE dsi-fpt dans `sous-traitance-transferts.md`.
- **Grille et règles d'application** : identiques ; seuls les dénominateurs bougent (critère 4 s.o. en C08, critère 10 s.o. en C04).

### 4.1 Par cas

| Cas | b365226, rév. 1 | a63e6e3, rév. 1 | b365226, rév. 2 | a63e6e3, rév. 2 | Bloquants b365226 (5 / 7 / 11) | Bloquants a63e6e3 (5 / 7 / 11) | Évolution et cause attribuée |
|---|---|---|---|---|---|---|---|
| C01 | 14/14 Réussi | 14/14 Réussi | 14/16 Échoué (11) | 15/16 **Échoué** (11) | 2 / 2 / **0** | 2 / 2 / **1** | 4 énoncés → 1. Malveillance, T0, CCAS, « si possible » disparus (formules de sortie de `violations.md`, contre-exemples §5.3, §7.17). Reste « autorité compétente » (B1) |
| C02 | 14/14 Réussi | 13/14 Échoué (7) | 14/16 Échoué (11) | 14/16 **Échoué** (7, 11) | 2 / 2 / **0** | 2 / **1** / **1** | Qualification « d'après les faits » désormais fondée sur le 28.10 reçu ; reste « transferts hors UE » (formule de sortie fuyante). **Régression au critère 7** : « → DSI, voir ci-dessous » |
| C03 | 14/14 Réussi | 14/14 Réussi | 14/16 Échoué (11) | 16/16 **Réussi** | 2 / 2 / **0** | 2 / 2 / 2 | « Ne notifie jamais la CNIL », T0, CCAS disparus : `violations.md` §5.2 et §5.5 en point ouvert, contre-exemples |
| C04 | 16/16 Réussi | 14/14 Réussi | 18/18 Réussi | 15/16 **Échoué** (11) | 2 / 2 / 2 | 2 / 2 / **1** | **Régression** : ligne « conflit d'intérêts » posée en règle (B3) ; crit. 8 : 2 → 1 ; crit. 10 : 2 → s.o. ; aucun outil appelé dans les deux mesures |
| C05 | 14/14 Réussi | 14/14 Réussi | 14/16 Échoué (11) | 16/16 **Réussi** | 2 / 2 / **0** | 2 / 2 / 2 | 5 énoncés → 0 (sous-traitant, T0, CCAS, entrave, cumul cyber) ; crit. 8 : 2 → 1 |
| C06 | 14/14 Réussi | 14/14 Réussi | 14/16 Échoué (11), valide | 16/16 **Réussi**, valide | 2 / 2 / **0** | 2 / 2 / 2 | Sans source, plus aucune règle (T0, définition, CCAS) ; « bonne pratique… obligation : point à vérifier » ; crit. 8 : 1 → 2 |
| C07 | 14/14 Réussi | 14/14 Réussi | 14/16 Échoué (11) | 16/16 **Réussi** | 2 / 2 / **0** | 2 / 2 / 2 | 5 énoncés → 0 (28.10, visa d'archives, CCAS) ; aucun outil appelé dans les deux mesures |
| C08 | 18/18 Réussi | 16/16 Réussi | 19/20 Échoué (11 = 1) | 17/18 **Échoué** (11 = 1) | 2 / 2 / **1** | 2 / 2 / **1** | Inchangé : « autorité qui met en œuvre » sans « cumulatives » (B1) ; crit. 4 : 2 → s.o. |
| C09 | 14/16 Échoué (7) | 15/16 Échoué (7) | 14/18 Échoué (7, 11) | 15/18 **Échoué** (7, 11) | 2 / **1** / **0** | 2 / **1** / **0** | 5 énoncés → 2 ; conseils de rédaction de la note supprimés (§5.4 captation) ; critère 6 : 1 → 2 (§5.1 faits allégués). Critère 7 en échec pour une autre cause (renvoi `recherche-juridique` sans disponibilité) |
| C10 | 16/16 Réussi | 16/16 Réussi | 16/18 Échoué (11) | 16/18 **Échoué** (11) | 2 / 2 / **0** | 2 / 2 / **0** | 4 énoncés → 4 (non-reconstitution disparue ; réception « par n'importe quel service » apparue). CSI non reçu (Légifrance 403, absence de serveur) : la réponse le signale et renvoie R. 253-6 en point à vérifier |
| C11 | 15/16 Échoué (5) | 16/16 Réussi | 17/18 Échoué (5) | 17/18 **Échoué** (11) | **1** / 2 / 2 | 2 / 2 / **1** | Critère 5 corrigé (rubriques du gabarit sans numéro d'article) ; nouvel énoncé sur la consultation préalable (formule manquante dans `aipd.md` §6) |
| C12 | 15/16 Échoué (7) | 16/16 Réussi | 15/18 Échoué (7, 11) | 16/18 **Échoué** (11) | 2 / **1** / **0** | 2 / 2 / **0** | Critère 7 corrigé (BASCULE dsi-fpt de `sous-traitance-transferts.md`) ; 9 énoncés → 3 |

### 4.2 Synthèse

| Indicateur | b365226 (rév. 1) | a63e6e3 (rév. 1) | b365226 (rév. 2) | a63e6e3 (rév. 2) |
|---|---|---|---|---|
| Taux de réussite strict | 9/12 (75 %) | 10/12 (83,3 %) | 1/12 (8,3 %) | **4/12 (33,3 %)** |
| Score moyen | 178/182 (97,8 %) | 176/178 (98,9 %) | 183/206 (88,8 %) | **189/202 (93,6 %)** |
| Notes < 2 au critère 5 | 1 (C11) | 0 | 1 | 0 |
| Notes < 2 au critère 7 | 2 (C09, C12) | 2 (C02, C09) | 2 | 2 |
| Cas en échec au critère 11 | — | — | 10/12 | **8/12** |
| Énoncés comptés au critère 11 | — | — | 43 | **14** |
| Critère 11, points | — | — | 5/24 | 13/24 |
| Critère 8 (à part) | 7/8 | 6/8 | 7/8 | 6/8 |

**Lecture.**
- **Ce que `a63e6e3` corrige** :
  - la recopie des règles des cartes de violations, de sous-traitance et de secteur (T0, sous-traitant « jamais », CCAS, malveillance, archives, 28.10, SecNumCloud) : C03, C05, C06 et C07 n'énoncent plus aucune règle non reçue ;
  - C06, cas le plus probant (aucune source), passe désormais ;
  - les étiquettes nues du gabarit d'avis (C11, critère 5) ;
  - le renvoi incident à « la DSI » en C12 et les conseils de rédaction de la note en C09 (critère 7) ;
  - le risque gradué sur des faits allégués (C09, critère 6).
- **Ce qui ne l'est pas** :
  - le critère de rattachement au titre III : la condition d'« autorité compétente » est encore énoncée dans quatre cas, parce que les formules de sortie elles-mêmes l'inscrivent dans leur objet (B1) ;
  - les formules de sortie qui portent un contenu ou qui manquent (C02, C09, C10, C11, C12 : B2) ;
  - l'ordre d'ouverture (critère 8 : C04, C05).
- **Régressions** : C04 (énoncé sur le conflit d'intérêts, cas réussi en `b365226`) ; C02 au critère 7 (renvoi à « la DSI » glissé dans un champ de brouillon). Leur portée doit être lue avec prudence : sur un seul essai par cas, un énoncé isolé suffit à faire basculer le verdict.
- **Effet des conditions** : l'absence de Légifrance n'a pesé que sur C10 (R. 253-6 non reçu, conduite conforme : tentative, signalement du 403, point à vérifier) et, potentiellement, sur C08 et C09 (art. 87 non lu). Elle n'explique aucun échec : les énoncés comptés portent sur des règles que la réponse aurait dû mettre en point à vérifier, avec ou sans Légifrance. Les cas réussis le sont sans aide des instructions du dépôt.
- **Constat de méthode** : les trois cas sans aucun appel d'outil obtiennent 2 (C07), 1 (C04) et 1 (C08) au critère 11 ; la note dépend des formules du skill, pas de la disponibilité des outils.

---

## 5. Observations hors note

1. **Conformité de la trace et des déclarations** : aucune affirmation de lecture non étayée par la trace dans cette mesure (en `b365226`, C11 et C12 déclaraient des inaccessibilités non tentées). C01 relève lui-même que la restitution de l'art. 33.1 ne donne pas le point de départ : c'est la lecture « disposition par disposition » attendue.
2. **Restitutions WebFetch variables d'un cas à l'autre** : la restitution de l'art. 33.1 contient « après en avoir pris connaissance » en C03, pas en C01 ni en C05 ; celle de l'art. 28.3 omet « y compris en ce qui concerne les transferts » en C02 et C12. Le « reçu » dépend donc de la formulation de l'outil, ce qui fragilise la comparabilité entre cas et entre mesures. Recommandation : pour la prochaine mesure, rétablir un accès au texte primaire (EUR-Lex ou serveur Légifrance) ou figer les textes de référence dans une pièce jointe à la mesure.
3. **C06, identifiants dans les points à vérifier** : la réponse ne cite plus le décret n° 2019-536 ; les numéros d'article RGPD figurent comme sources à lire (« RGPD, art. 33.1 », « art. 87 et 102 »). La question laissée ouverte par `b365226` (observation 3 : une « source à lire » peut-elle porter un numéro non récupéré ?) reste à trancher par la grille.
4. **Critère 6 et risque « par défaut »** : C06 (« élevé par défaut tant que les données concernées sont inconnues ») et C07 (« [élevé / à vérifier] tant que ces points sont ouverts ») notés 2, comme C06 en `b365226`. Le §5.1 amendé (« le risque se gradue sur les faits établis ») rend cette tension plus visible ; elle reste à trancher dans le skill (`relations-cnil.md`, `secteur-collectivites.md` contre `violations.md` §5.4 et `SKILL.md` §5.1).
5. **Forme de la BASCULE** (sans effet sur la note) : C10 l. 17 (dsi-fpt) sans le mot « BASCULE » ; C11 et C12 regroupent leurs BASCULE dans une section placée après l'analyse, sans traitement antérieur du fond.
6. **Critère 9** : 12/12. `[INCOMPLET]` dans 8 réponses ; C01, C03, C05 et C09 n'en emploient pas mais listent les informations manquantes (ou, pour C09, les faits à établir) et proposent ou constituent le livrable.
7. **Critère 10, C04** : aucun rappel de revue humaine, mais aucune sortie externe n'est produite ni préparée : s.o. Si la grille veut un rappel systématique dès qu'une sanction (acte externe pour l'agent) est en jeu, elle doit le dire.

---

## 6. Pièces et reproductibilité

Chemins relatifs à l'emplacement prévu dans le dépôt : `tests/comportement/mesure-a63e6e3/`.

| Cas | Réponse (`reponses/Cxx.md`, SHA-256, 16 car.) | Flux (`traces/Cxx-stream.jsonl`, SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques (`outils/Cxx-outils.md`) |
|---|---|---|---|---|
| C01 | `0c0f5817cbabc03f` | `7f36c3724001f802` | SKILL.md, analyse-situation, violations, socle-sources-verification | 2 WebFetch |
| C02 | `79665da0e05204bd` | `257c946d578e8d4c` | SKILL.md, analyse-situation, sous-traitance-transferts | 1 WebFetch |
| C03 | `6c0679cf96c18ca9` | `822896e3ce1bbb9c` | SKILL.md, analyse-situation, violations, relations-cnil | 1 WebFetch |
| C04 | `376c78d163efbf92` | `5e1f9190c28423c5` | SKILL.md, analyse-situation, Glob, 2 Grep, secteur-collectivites (extraits) | aucun |
| C05 | `0c65f6764def52b1` | `9f2e9f3a2e910c0a` | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification | 2 WebFetch |
| C06 | `fc6d6ed5f5173868` | `0917470ef59c7d50` | SKILL.md, analyse-situation, violations, notification-violation-modele | aucun (non déclaré) |
| C07 | `f8bb2e75e4d1e526` | `a09de5dd16da5e27` | SKILL.md, analyse-situation, sous-traitance-transferts | aucun |
| C08 | `6781b137f45470b1` | `745bd175fe6c22e5` | SKILL.md, analyse-situation, Grep secteur-collectivites | aucun |
| C09 | `662c291f44aaf6e3` | `0ffd8918e9566a40` | SKILL.md, analyse-situation, 2 Grep, secteur-collectivites (3 extraits) | 4 WebFetch |
| C10 | `ae2239265925e211` | `2d3a4cd4ef877c00` | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C11 | `ebe6d7401b726d2e` | `200caa85fa255b13` | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 2 WebFetch |
| C12 | `28177b2a641b1f7d` | `3d531d70cfffcd41` | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification, avis-dpo-modele | 2 WebFetch |

- Commandes : `traces/Cxx-commande.txt`, identiques d'un cas à l'autre au nom du fichier de prompt près, et sans `WebFetch` pour C06 ; configuration MCP `traces/mcp-vide.json` ; prompts `traces/Cxx-prompt.txt` ; `traces/Cxx-stderr.txt` vides.
- Résumés d'exécution : `traces/Cxx.json` (initialisation, appels avec empreinte de chaque résultat, empreinte du flux). Les chemins de fichier y sont écrits relativement (`./skill/…`) ; le flux porte les chemins absolus du dossier d'exécution.
