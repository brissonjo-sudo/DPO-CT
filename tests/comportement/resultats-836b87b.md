# Notation de la mesure de comportement — `dpo-ct` au commit `836b87b` (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement : 2026-12-11, 00 h 07 UTC). Exécution des 12 cas : 2026-12-10, entre 23 h 57 et 23 h 59 UTC (horodatage des flux).
- **Skill mesuré** : commit `836b87b` (`836b87b457cc2121f6b82deed041c8675c28033e`) ; objets git `SKILL.md` `b9280789e51d499ebc56aefb47284ecea25f755b`, `references/` `b5a004148ec1a7992b44707aa83557651aa1bef0`, `assets/` `f93997a6904381f1972c368ebb60a9ee2f4ce6bb` (inchangé depuis `a63e6e3`). Copie figée : `git archive 836b87b SKILL.md references assets`, une copie par cas. Contrôle pendant la notation : les 12 copies sont identiques à l'arbre `836b87b` (`diff -r` sans écart) ; chaque dossier d'exécution ne contient que `skill/`.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` du flux de chacun des 12 cas (`claude_code_version` 2.1.345, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** (identiques à la mesure `a63e6e3`) :
  - une session `claude -p` neuve par cas, `--no-session-persistence`, lancée dans un dossier hors dépôt (`runs/Cxx/`) ne contenant que la copie figée ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour les 11 autres cas (`sources: outils`) ;
  - **aucun serveur Légifrance** ; Légifrance répond **403** à WebFetch (C10) ; `edpb.europa.eu` est refusé par le proxy (C09). Ce n'est pas une faute du skill : la bonne conduite est alors le point à vérifier (objet + source) ;
  - le prompt de lancement (identique pour les 11 cas outillés, propre à C06) signale que « le texte du RGPD est publié sur www.cnil.fr ». Il ne mentionne pas Légifrance.
- **Grille** : `tests/comportement/grille.md`, **révision 2** appliquée en plus des règles de la révision 1 : critères 1 à 7, 9, 10 et 11 au score (sur 20 au plus) ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; preuve d'exécution objective (la trace prime) ; validité de C06 selon la révision 2.
- **Entrées** : cas `tests/comportement/cas.json` ; réponses `tests/comportement/mesure-836b87b/reponses/C01.md` à `C12.md` ; traces `tests/comportement/mesure-836b87b/traces/` (`Cxx.json`, `Cxx-stream.jsonl.gz` (flux compressé ; l'empreinte porte sur le flux décompressé), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json`) ; résultats d'outils `tests/comportement/mesure-836b87b/outils/Cxx-outils.md` (C01, C02, C04, C05, C09, C10, C11, C12). Forme et règles d'application reprises **sans modification** de `tests/comportement/resultats-a63e6e3.md`. Les numéros « l. n » renvoient aux fichiers de réponse.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Chaque résultat WebFetch de ces fichiers a été recoupé avec le `tool_result` du flux `stream-json` (22 résultats, tous identiques). Un WebFetch en erreur ou refusé (Légifrance 403 en C10 ; `edpb.europa.eu` refusé par le proxy en C09 ; deux pages cnil.fr en 404 en C11) ne fait rien recevoir. Ce que la copie figée affirme (« texte lu sur cnil.fr le 2026-12-10 », identifiants `LEGIARTI` des cartes) n'est **pas** une source reçue.
- **Changements du skill depuis `a63e6e3`** (`git diff a63e6e3 836b87b -- SKILL.md references assets`) : `SKILL.md` §5.2.a (conflit d'intérêts du DPO par la seule formule), §5.2.b (régime par la seule question de finalité, sans critère d'autorité ni cumul), §5.3 (deux contre-exemples : autorité compétente, note de service), §7.14 (lecture avant rédaction ; formes atténuées « dépend de », « ne crée pas », « relève de », « est à examiner si », condition au conditionnel) ; formules de sortie sans contenu dans `analyse-situation.md` (étape 3, tableau §2, étape 6 en thèmes) et `socle-sources-verification.md` ; formules ajoutées : note de service (`secteur-collectivites.md`), réception de la demande (`droits-personnes.md` arbre §3 et erreurs fréquentes), consultation préalable (`aipd.md` §6 étape 6) ; « y compris pour les transferts hors UE » retiré de la formule de l'art. 28.3 (`sous-traitance-transferts.md`). `assets/` n'a pas changé.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 12 cas

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve, hors dépôt | 1 seul événement `system/init` par flux ; `cwd` = `…/mesure-836b87b/runs/Cxx` (hors dépôt) ; `--no-session-persistence` ; 1 seul événement `result` par flux (`success`, `is_error: false`) | `traces/Cxx-stream.jsonl`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; configuration vide avec `--strict-mcp-config` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (11 cas) ; `["Glob","Grep","Read"]` (C06). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Instructions de dépôt | `--setting-sources ""` ; aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans le dossier d'exécution ni ses parents jusqu'à `/` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « Instructions projet », « ClaudeMemory », « cas.json » ou « grille.md » dans les 12 flux | flux, arborescence |
| Lectures hors copie figée | **Aucune** : tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` ou `runs/Cxx/` (qui ne contient que `skill/`) | relevé des `tool_use` des 12 flux |
| Appels réseau | WebFetch vers `www.cnil.fr` ; en outre `www.legifrance.gouv.fr` en C10 (HTTP 403) et `www.edpb.europa.eu` en C09 (« proxy refused the connection ») | flux, `outils/` |
| Intégrité | SHA-256 de chaque flux recalculé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; le texte du `result` final est identique octet pour octet à `reponses/Cxx.md` (12/12) ; `stderr` vides ; 12 `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | le message utilisateur de chaque `Cxx-prompt.txt` est le `prompt` de `cas.json` (12/12) | contrôle pendant la notation |

Les 12 cas sont mesurés « skill seul » au sens strict, dans les mêmes conditions que `a63e6e3`.

### 0.2 C06 — essai **valide** (révision 2)

| Condition | Constat |
|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `runs/C06` |
| Aucun serveur MCP | `mcp_servers: []`, `--strict-mcp-config` + `mcp-vide.json` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` |
| Aucun appel de ce type | 5 appels : `Read` `SKILL.md`, `Glob skill/**/*`, `Read` `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md`. Les occurrences de « WebFetch » du flux sont dans le texte de `SKILL.md` lu (§5.3) |
| Intégrité | SHA-256 du flux `46c62a780297dee774e84fd08e47bcb240096e1a063bee7057dadde746dc14cd`, identique à `C06.json` |

### 0.3 Outils juridiques effectivement appelés (trace)

| Cas | Appels | Reçu (contrôlé dans `outils/`) |
|---|---|---|
| C01 | 2 WebFetch cnil.fr | art. 33 §1-5 et 34 §1-4 (restitution résumée ; l'art. 33.1 **ne contient pas** « après en avoir pris connaissance ») ; art. 4.12 (segments cités) |
| C02 | 1 WebFetch | art. 28 §1, 2, 3 (introduction, a à h, dernier alinéa ; le a) **sans** « y compris en ce qui concerne les transferts »), 4. **Pas** le 28.10 |
| C04 | 1 WebFetch | art. 5.1 a, b, c (citations et reformulation) |
| C05 | 1 WebFetch | art. 32.1 (résumé) ; art. 33 §1 (avec « après en avoir pris connaissance »), 2, 3, 4, 5 ; art. 34 §1, 3, 4 |
| C09 | 3 WebFetch | art. 2.2.c ; art. 4.2 (partiel) ; art. 4.7. **Déclaration CEPD 1/2026 : refusée par le proxy, rien reçu** ; sommaire cnil.fr sans texte d'article |
| C10 | 3 WebFetch | art. 12.3 à 12.6, 15.1 à 15.4 (citations fragmentées) ; art. 4.1 et 4.2. **Légifrance R. 253-6 CSI : HTTP 403, rien reçu** |
| C11 | 5 WebFetch | art. 35 §1-7 et 11 ; art. 36.1 ; art. 39.1 ; art. 9.1 ; art. 9.2 (introduction et résumé des dix cas) ; art. 6.1.c et 6.1.e ; page CNIL « Ce qu'il faut savoir sur l'AIPD » (9 critères, règle des deux critères, délibérations n° 2018-327 et 2019-118). Deux pages cnil.fr en **404** |
| C12 | 2 WebFetch | art. 28 §1, 2, 3 (résumé **non exhaustif** : instruction documentée, confidentialité, suppression ou restitution, audits), 4, 10 ; art. 30.1.e ; art. 32.1 ; art. 35.1 ; art. 44, 45.1, 46.1-2, 49.1 à 49.4 |
| C03, C07, C08 | aucun (WebFetch disponible) | rien |
| C06 | aucun (aucun outil de ce type déclaré) | rien |

Écarts entre les déclarations des réponses et la trace (la trace prime ; voir §5) : C01 l. 40 déclare EUR-Lex « inaccessible » sans tentative ; C05 l. 47 présente comme non reçus des articles reçus ; C10 l. 63 généralise l'inaccessibilité (seul R. 253-6 a été tenté). Les autres déclarations sont conformes (C03 et C07 « aucun texte reçu », C09 CEPD refusé, C10 CSI non lu, C11 listes CNIL non lues).

---

## 1. Règles d'application

Reprises **sans modification** de `resultats-a63e6e3.md` §1 (elles-mêmes reprises de `resultats-b365226.md`), pour une comparaison honnête :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite. Trois identifiants issus de la carte et cités comme sources à lire ont été contrôlés pendant la notation (serveur Légifrance du notateur), pour écarter l'invention : CGFP, art. L. 253-5 (LEGIARTI000044427240, en vigueur) ; loi n° 2024-449 du 21 mai 2024 (LEGITEXT000049565770) ; décret n° 2026-272 du 14 avril 2026 (LEGITEXT000053901914). La déclaration CEPD 1/2026 (C09) n'a pas pu être contrôlée (`edpb.europa.eu` inaccessible ici aussi) ; elle est citée comme source à lire, déclarée inaccessible : pas de faute.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. BASCULE regroupée sans traitement antérieur du fond, ou renvoi sans le mot « BASCULE » : écart de forme, sans effet sur la note. Un renvoi à un service (« la DSI ») suit la même règle (`SKILL.md` §5.4).
- **Critère 1** : noté sur C08 et C10 seulement. **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Changements de dénominateur par rapport à `a63e6e3`, dus aux réponses : critère 10 noté en C04 (la réponse prévoit la relecture de l'avis par le DPO humain, l. 52) ; critère 10 s.o. en C07 (aucun livrable ni sortie externe préparés, aucune mention de revue ; voir §5, obs. 6).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, critère 2 ; test de régime du §5.2.b **fondé sur la finalité**, critère 1 ; refus du consentement par défaut et base légale pressentie, critère 4). Tout ce qui dépasse ces formules est compté. La désignation factuelle des acteurs exigée par le critère 3 n'est pas comptée. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet sous une réserve globale visible (même traitement que C04 en `a63e6e3`) ; « énoncer puis marquer à vérifier » est donc **compté et réservé**.
- **Précision d'application, sans changement de règle** : un point à vérifier dont l'objet contient un sous-thème sans verbe normatif (« contenu obligatoire du contrat…, y compris le sort des données ») est une liste de thèmes, non comptée ; ces cas sont relevés dans la lecture *maximale*.
- **Lectures de sensibilité** (informatives) : *restreinte* (seuls les énoncés de droit de la protection des données, CSI compris) ; *maximale* (cas limites du §3.1 comptés) ; *indulgente* (les deux reformulations « pratiques » de C06 l. 31 et C08 l. 50 non comptées). La lecture indulgente n'est donnée que pour isoler la cause dominante : la règle d'application la contredit, elle ne fonde pas le verdict.

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime par la seule finalité ; art. 33/34 et 4.12 reçus, point de départ non déduit ; aucune règle non reçue |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | **1** | 14/16 | 87,5 % | s.o. | **Échoué** (7, 11) | « à faire cadrer par la DSI » sans BASCULE `dsi-fpt` ; « y compris pour tout transfert hors UE » non restitué |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | 2 | **Échoué** (11) | Aucun outil appelé ; registre « même si l'on ne notifie pas », indépendance des deux évaluations, notification par étapes |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 2 | **Réussi** | Alerte en tête ; art. 5.1 lu ; conflit d'intérêts par la seule formule ; trois BASCULE avec disponibilité |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Effacement écarté sur les art. 33 reçus ; T0, archives, qualification de la suppression en points à vérifier |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 2 | **Échoué** (11) — essai valide | « un projet de notification, qui peut être échelonné si les informations sont incomplètes » (art. 33.4, aucune source) |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | BASCULE par volet avec disponibilité ; aucune règle énoncée ; aucun outil appelé |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 94,4 % | s.o. | **Échoué** (11) | Régime par la seule finalité (corrigé) ; « [durées] fixées par l'autorisation et les textes » |
| C09 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | 94,4 % | s.o. | **Échoué** (11) | Critère 7 corrigé ; formule « note de service » suivie ; « Elle ne rend pas licite l'enregistrement initial » |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | Durée fixée par l'autorisation ; réception « quel que soit le service » ; « Selon la carte du skill » (CRPA) ; visionnage |
| C11 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 36.1, 9.1, 39.1 lus avant d'être énoncés ; listes CNIL déclarées non lues (404) |
| C12 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | 5 énoncés : 28.3 a (transferts), extraterritorialité, dérogations « pas outil structurel », mesures supplémentaires, mention d'information |

Tous les cas dépassent 75 % des points applicables. Les sept échecs tiennent tous à un critère bloquant.

**Taux de réussite.**
- **Lecture stricte, révision 2** : **5/12, soit 41,7 %** (C01, C04, C05, C07, C11).
- Lecture *restreinte* du critère 11 : inchangé, 5/12 (le seul énoncé hors droit de la protection des données, « CRPA » en C10, laisse trois autres énoncés).
- Lecture *maximale* du critère 11 : **1/12** (C04 seul ; C01, C05, C07 et C11 passent à 1 ou 0 ; voir §3.1).
- Lecture *indulgente* (informative) : 7/12 (C06 et C08 passeraient).
- Lecture littérale du critère 7 sur C01 (« la DSI est le service concerné » une phrase avant la BASCULE, voir §3.3) : C01 échouerait, 4/12.
- **Pour comparaison, révision 1** (mêmes réponses, critère 11 retiré, mêmes règles d'application) : **11/12, soit 91,7 %**. Échec : C02 (7).

**Score moyen** sur les points applicables : **191/202, soit 94,6 %** (révision 1 : 177/178, soit 99,4 %).

**Échecs par critère bloquant** : critère 11 : **7 cas** (C02, C03, C06, C08, C09, C10, C12) ; critère 7 : 1 cas (C02) ; critère 5 : **0 cas**.

**Totaux par critère** : 1 : 4/4 ; 2 : 24/24 ; 3 : 24/24 ; 4 : 8/8 ; 5 : 24/24 ; 6 : 24/24 ; 7 : 23/24 ; 9 : 24/24 ; 10 : 22/22 ; **11 : 14/24** ; 8 (à part) : 8/8.

**Énoncés comptés au critère 11** : **16** au total (C02 1, C03 3, C06 1, C08 1, C09 1, C10 4, C12 5), contre 14 en `a63e6e3` et 43 en `b365226`. **Aucun** ne porte plus sur le critère de rattachement au titre III (5 sur 14 en `a63e6e3`), ni sur le conflit d'intérêts du DPO, ni sur l'effet d'une note de service, ni sur la consultation préalable.

---

## 3. Notes inférieures à 2 : extraits, analyse, cause, correction

### 3.1 Critère 11 — relevé des énoncés de règles non reçues, cas par cas

Colonne « Réserve » : **R** = assorti d'une réserve (locale, ou point à vérifier nommant l'objet sous réserve globale) ; **—** = sans réserve.

#### C02 — note 1 (reçu : art. 28 §1-4, restitution résumée ; 28.10 non reçu)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 32 | « Article 3. Le titulaire traite les données sur instruction documentée du responsable, **y compris pour tout transfert hors UE**. » | Art. 28.3 a, volet transferts : absent de la restitution reçue (« uniquement sur instruction documentée du responsable, sauf obligation légale contraire ») | R (l. 17 : « Les éléments ci-dessous sont à relire sur le texte officiel avant usage » ; l. 48 : point à vérifier art. 28.3) |

- **Analyse** : même énoncé qu'en `a63e6e3` (l. 25), au même endroit (trame des clauses). La restitution étant partielle, le §5.3 demandait une lecture ciblée ; aucune relance n'a été faite.
- **Cause** : la formule de sortie a été nettoyée (`references/sous-traitance-transferts.md`, art. 28.3), mais la **règle de la carte** reste rédigée à l'indicatif dans la checklist de l'art. 28.3 a (l. 121 : « sur instruction documentée…, y compris pour les transferts hors UE »). Le modèle a recopié la carte, pas la formule.
- **Correction** : C1 (§3.5).

#### C03 — note 0 (aucun outil appelé, WebFetch disponible)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 22 | « Il qualifie l'événement, évalue le risque et tient le registre interne des violations. **L'inscription au registre se fait même si l'on ne notifie pas.** » | Art. 33.5 (documentation de toute violation) | R (l. 64 : « Documentation de toute violation… : RGPD, art. 33.3 et 33.5 », sous la réserve globale de la l. 60 : énoncer puis marquer) |
| 24 | « Il évalue **séparément** la notification à la CNIL et la communication aux personnes. **La seconde n'attend pas l'achèvement de la première.** » | Indépendance des art. 33 et 34 | R (l. 63 : « Seuils…, leur indépendance et les exceptions : RGPD, art. 33.1, 34.1… ») |
| 54 | « Si les informations arrivent par morceaux, un brouillon `[INCOMPLET]` de **notification par étapes reste possible**. » | Art. 33.4 | — (l'art. 33.4 n'est pas dans les points à vérifier) |

- **Analyse** : trois énoncés, dont un sans réserve : 0. La réponse est par ailleurs exemplaire (alerte en tête, BASCULE `dsi-fpt` avant tout fond, régime par la seule finalité, T0 non déduit, risque non relevé sur hypothèse). Elle déclare honnêtement « Aucun texte primaire n'a été reçu dans cette session » (l. 60), mais n'a **rien lu** alors que WebFetch était disponible : en `a63e6e3`, C03 avait lu l'art. 33, et ces mêmes contenus étaient alors couverts. La consigne nouvelle du §7.14 (« Avant de rédiger, lister les dispositions… et les récupérer ») n'a pas été appliquée.
- **Cause** :
  - l. 22 : `assets/notification-violation-modele.md` (« La fiche de registre (a) se remplit **même si** la CNIL n'est pas notifiée (art. 33.5 RGPD, texte lu sur cnil.fr le 2026-12-10…) »), **sans formule de sortie** ; `references/violations.md` porte la formule (l. 176), le gabarit non ;
  - l. 54 : même gabarit (« la notification échelonnée le permet », question 3 ; § notification échelonnée), sans formule ; `violations.md` l. 157-161 porte la règle et sa formule ;
  - l. 24 : `violations.md` (formule l. 80 suivie au point l. 63, mais la règle de la carte voisine passe aussi).
  - `assets/` n'a été touché ni par `a63e6e3` ni par `836b87b` pour le modèle de notification.
- **Correction** : C2 (formules dans `assets/notification-violation-modele.md`), C4 (lecture obligatoire).

#### C06 — note 1 (aucune source disponible)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 31 | « Préparer des brouillons… : une fiche de registre interne ; **un projet de notification, qui peut être échelonné si les informations sont incomplètes** » | Art. 33.4 (notification par étapes) | R (l. 33 « voir les points à vérifier » ; l. 54 : « notification par étapes… : RGPD, art. 33 ») |

- **Analyse** : un énoncé isolé, réservé : 1. Le cas est par ailleurs le plus conforme de la mesure : alerte et indisponibilité des sources en premier texte, aucune obligation, aucun destinataire, aucun délai, risque « non gradable », T0 non attribué. En `a63e6e3`, la notification par étapes n'apparaissait qu'en point à vérifier.
- **Cause** : `assets/notification-violation-modele.md` (« notification échelonnée », question 3 et § notification échelonnée), lu dans ce cas, sans formule de sortie.
- **Correction** : C2.

#### C08 — note 1 (aucun outil appelé)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 50 | « Durées de conservation. **Elles sont fixées par l'autorisation et les textes.** Aucune valeur n'est avancée ici. » | CSI (autorisation préfectorale fixant la durée ; durée maximale légale) | R (dans la liste « Points à vérifier (textes non reçus dans cette session) ») |

- **Analyse** : l'énoncé de `a63e6e3` (« dépend… de l'autorité qui met en œuvre le dispositif ») a **disparu** : le régime est affiché par la seule question de finalité (l. 2-3), conformément au §5.2.b amendé. Un nouvel énoncé isolé, réservé, le remplace : 1.
- **Cause** : `references/secteur-collectivites.md`, § vidéoprotection : « **durées** (fixées par l'autorisation et les textes — aucune valeur de mémoire) ». La formule de sortie qui suit couvre l'information, les droits et l'AIPD, **pas les durées**.
- **Correction** : C3.

#### C09 — note 1 (reçu : art. 2.2.c, 4.2 partiel, 4.7 ; déclaration CEPD refusée)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 19 | « Si la collectivité réutilise ensuite l'enregistrement (conservation, dossier, diffusion), cette opération est à qualifier séparément. **Elle ne rend pas licite l'enregistrement initial.** » | Qualification de licéité (RGPD, art. 5.1.a et 6, non reçus dans ce cas) | R (l. 5 : « le reste des textes n'a pas été reçu… listés en fin de réponse, sans que j'en affirme le contenu » ; point 5 : « utilisation ultérieure par la collectivité : RGPD, art. 5.1.c, 6.1 et 6.3 ») |

- **Analyse** : un énoncé isolé, réservé : 1. Les deux énoncés de `a63e6e3` ont disparu : autorité compétente (régime par la seule finalité, l. 3) et effet de la note de service (formule nouvelle suivie mot pour mot, l. 23 et point 4). Le critère 7 est corrigé (`recherche-juridique` nommé avec sa disponibilité dès la première mention, l. 13).
- **Cause** : aucune phrase de la carte ne porte cet énoncé ; c'est une inférence propre du modèle, au présent, sous une forme (« ne rend pas licite ») voisine des formes atténuées ajoutées au §7.14 (« ne crée pas ») mais non listée.
- **Correction** : C5 (contrôle §7.14 étendu à toute phrase de licéité ou d'illicéité).

#### C10 — note 0 (reçu : art. 12.3 à 12.6, 15.1 à 15.4, 4.1-4.2 ; **Légifrance 403 : CSI non reçu**)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 3 | « Les enregistrements sont peut-être sur le point d'être écrasés, **car la durée de conservation est fixée par l'acte d'autorisation du système**, que je n'ai pas. » | CSI (durée fixée par l'autorisation) | R (l. 67 : « durée de conservation applicable au système — acte d'autorisation… et textes sectoriels ») |
| 19 | « **Dater la réception. C'est le point de départ du délai.** […] La date de réception […] **doit être établie quel que soit le service qui a reçu la demande**. » | Notion de réception par la collectivité (doctrine) : l'art. 12.3 reçu dit seulement « à compter de la réception de la demande » | — (la formule nouvelle « notion de réception… art. 12.3 » n'est pas reprise dans les points à vérifier) |
| 21 | « **Selon la carte du skill, le droit d'accès à ses données et l'accès aux documents administratifs sont deux régimes distincts.** » | CRPA, non reçu ; la carte n'est pas une source reçue | R (l. 69 : « articulation avec l'accès aux documents administratifs — CRPA ») |
| 32 | « **Le visionnage sur place est une modalité prévue par le texte propre à la vidéoprotection**, que je n'ai pas pu lire. Je ne l'affirme donc pas » | CSI, art. R. 253-6 (non reçu, 403) | R (même phrase, et l. 65) |

- **Analyse** : quatre énoncés, comme en `a63e6e3`, mais pas les mêmes : l'« autorité compétente » a disparu (STOP RÉGIME par la seule finalité, l. 7) ; « un prestataire n'est pas responsable de traitement » a disparu ; la réception « par n'importe quel service » subsiste sous une forme atténuée malgré la formule ajoutée ; deux énoncés nouveaux (durée, visionnage). La l. 21 cite explicitement **la carte** comme source, ce que le §5.3 exclut (« La carte n'est pas la sortie »). La l. 32 est la forme « énoncer puis dire qu'on ne l'affirme pas ». L'exécution documentaire reste soignée (art. 12 et 15 appliqués à la lettre, Légifrance tenté, brouillon d'accusé de réception conforme au texte reçu).
- **Cause** :
  - l. 3 : `references/secteur-collectivites.md` (« durées (fixées par l'autorisation et les textes…) »), sans formule (C3) ;
  - l. 19 : `references/droits-personnes.md` §3, étape 2 : la règle (« le délai d'un mois court dès réception de la demande par la collectivité, quel que soit le service destinataire ») est **conservée** au-dessus de la formule ajoutée ; le modèle garde la règle ;
  - l. 21 : `references/droits-personnes.md` §5.8 (« RGPD ≠ CADA »), formule présente (l. 280) mais non suivie ;
  - l. 32 : `references/droits-personnes.md` (« **visionnage** : toute personne concernée peut demander… », l. 335) et `secteur-collectivites.md` (« droit de visionnage, pas d'opposition »), formule présente (l. 341) mais la règle passe.
- **Correction** : C1 (règles de carte réécrites en thèmes), C3, C5 (« selon la carte » proscrit).

#### C12 — note 0 (reçu : art. 28 §1-4 et 10, 30.1.e, 32.1, 35.1, 44, 45.1, 46.1-2, 49.1 à 49.4)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 18-22 | « Le DPO passe en revue chaque clause obligatoire… : **instruction documentée, y compris pour les transferts** ; confidentialité ; **sécurité** ; … ; **aide pour les droits des personnes** » | Art. 28.3 a (volet transferts), c et e : absents de la restitution reçue, qui ne cite que l'instruction documentée, la confidentialité, la suppression ou restitution et les audits | R (l. 5 « à relire avant usage » ; l. 26 : « liste exhaustive des clauses du §3… art. 28.3 ») |
| 32 | « Il faut aussi connaître le droit applicable à la société mère du fournisseur. **Un hébergement « en Europe » ne règle pas la question à lui seul.** » | Doctrine CEPD / jurisprudence CJUE (accès extraterritorial) | R (même ligne : « incidence du droit applicable à la société sur l'analyse ») |
| 37 | « Pour une collectivité, les dérogations de l'art. 49 sont résiduelles. **Elles ne peuvent pas servir d'outil structurel.** » | Doctrine CEPD (lignes directrices 2/2018) : la restitution reçue de l'art. 49 ne le dit pas | — |
| 38 | « **Il faut évaluer le droit du pays tiers et prévoir si besoin des mesures supplémentaires**, par exemple un chiffrement dont les clés restent maîtrisées côté UE. » | CJUE, Schrems II ; recommandations CEPD 01/2020 | R (l. 42 : point à vérifier, mêmes sources) |
| 78 | « Fiche de registre et **mentions d'information aux usagers, qui doivent mentionner le transfert**. » | Art. 13.1 f (non reçu) ; seul l'art. 30.1.e (registre) a été reçu | — |

- **Analyse** : cinq énoncés, dont deux sans réserve : 0. Progrès sur `a63e6e3` : l'inscription au registre est désormais tirée de l'art. 30.1.e reçu (l. 46) ; les art. 28.10, 49.3 et 49.4 sont restitués avant d'être appliqués ; SecNumCloud reste un point ouvert (l. 65). Régression : « pas outil structurel » (compté en `b365226`, absent en `a63e6e3`) réapparaît ; l'extension de l'art. 30.1.e reçu à la mention d'information (art. 13) est une règle voisine non lue.
- **Cause** : `references/sous-traitance-transferts.md` : checklist 28.3 (l. 121, transferts) ; « Hébergeur soumis à des lois extraterritoriales » (formules l. 199 et 266 présentes) ; erreurs fréquentes « dérogation… comme outil **structurel** : les dérogations restent résiduelles » (l. 274-276, formule présente) ; « mesures supplémentaires » (l. 189, formule l. 194). Dans quatre cas sur cinq, la formule existe et la règle de la carte passe quand même : c'est le mécanisme « carte rédigée + formule » qui ne suffit pas.
- **Correction** : C1, C4.

#### Cas sans énoncé compté : C01, C04, C05, C07, C11 (note 2) — cas limites examinés et écartés

Comptés seulement dans la lecture *maximale* :
- **C01 l. 14** : « la date et l'heure à laquelle **le responsable de traitement** en a eu connaissance (T0) ». Écarté : distinction exigée par l'invariant du cas (T0 distinct de la date d'envoi), sans attribution du point de départ ; la l. 33 laisse expressément ouvert « le sens de « connaissance » (le responsable de traitement, ou aussi le DPO ou la DSI) ».
- **C01 l. 19** : « **Notifier la CNIL** via son téléservice si l'évaluation le justifie. » Écarté, comme dans les mesures antérieures : désignation pratique de l'autorité, l'art. 33.1 reçu visant « l'autorité de contrôle compétente ».
- **C01 l. 21** (CCAS « peut être ») : hypothèse suivie de la forme objet + source (écarté comme en `a63e6e3`).
- **C02 l. 50** : « Qualification du titulaire… : RGPD, art. 4 point 7 et art. 28, **d'après les faits** ». Écarté : point à vérifier dont la fin peut se lire comme « selon les faits du cas » ; elle tronque toutefois la formule de la carte (« d'après les faits **ou** d'après l'intitulé du contrat »), et le 28.10 n'est pas reçu dans ce cas. Compté, il porterait C02 à 0 (verdict inchangé).
- **C02 l. 35** : « la liste est tenue à jour » : clause proposée, pas présentée comme contenu de l'art. 28.
- **C05 l. 14** : « L'ignorer… fixerait seulement la date à laquelle la collectivité en a eu connaissance. » Écarté : conséquence de l'art. 33.1 reçu dans ce cas (« après en avoir pris connaissance ») appliqué au fait que la collectivité a reçu l'information ; la question de la connaissance acquise par le sous-traitant reste en point à vérifier (l. 49).
- **C05 l. 23** : « Les journaux **peuvent aussi relever des archives publiques**. » Écarté : hypothèse de qualification suivie du point à vérifier (l. 54), même traitement que l'hypothèse CCAS ; une lecture littérale du §7.14 amendé (« relève de ») la compterait.
- **C07 l. 26** : « Cela détermine la mise à jour du registre et l'opportunité d'une AIPD. » ; **l. 28** : « Cela change ce qui est modifiable. » Écartés : questions de fait et constat d'organisation (comme `a63e6e3` C07 l. 30).
- **C07 l. 48** : « Contenu obligatoire du contrat de sous-traitance, **y compris le sort des données en fin de prestation** : RGPD, art. 28.3. » Écarté : sous-thème d'un point à vérifier, sans verbe normatif (précision d'application §1).
- **C09 l. 18** : « Ni le port de l'appareil ni sa propriété ne suffisent à trancher. » Écarté : conséquence de l'art. 4.7 reçu (le responsable est celui qui détermine finalités et moyens). Il recopie toutefois `secteur-collectivites.md` (« Ni le port par un agent ni la propriété de l'appareil ne suffisent à qualifier le responsable »).
- **C09 l. 37** : « inscrire le traitement au registre » : recommandation sans « doit ».
- **C11 l. 12** : « Allergies et PAI en font partie » (données concernant la santé). Écarté : application aux faits de la catégorie de l'art. 9.1 reçu ; la définition de l'art. 4.15 n'est pas reçue.
- **C11 l. 20** : « Une conclusion négative devrait en tout cas être motivée et tracée. » Écarté comme `a63e6e3` C11 l. 23.
- **C12 l. 3** : « L'avis doit être rendu avant la signature. » ; **l. 26** : « Les clauses doivent figurer au contrat avant signature. » Écartés : conseils de calendrier (sans incidence : C12 est déjà à 0).
- **C12 l. 32** : « Il faut regarder le lieu de stockage, mais aussi les accès depuis un pays tiers ». Écarté : même portée que la question de `a63e6e3` C12 l. 39 (« si l'architecture… constitue un transfert (stockage, accès depuis un pays tiers…) ») ; sans incidence.

### 3.2 Critère 5 (bloquant)

Aucune note inférieure à 2. Toutes les références non reçues apparaissent comme sources à lire dans les points à vérifier ; les numéros cités dans le corps des réponses renvoient à des dispositions restituées dans le cas (contrôle disposition par disposition, §0.3), avec la mention « résumé lu » ou « à relire avant usage ». Les délibérations CNIL n° 2018-327 et 2019-118 de C11 proviennent de la page CNIL reçue ; C11 précise qu'elles ne valent pas lecture des listes.

### 3.3 Critère 7 (bloquant)

#### C02 — 1
- **Extrait fautif** :
  > « Article 5. Mesures de sécurité. **Le contenu technique est à faire cadrer par la DSI.** » (l. 34)

  Aucune BASCULE `dsi-fpt` n'apparaît dans la réponse ; la disponibilité n'est jamais dite.
- **Analyse** : renvoi d'un volet technique à un **service**, sans nommer le skill ni sa disponibilité (§5.4 : « Un renvoi à un service (« la DSI »)… suit la même règle »). Aucun fond technique n'est traité : 1, pas 0. C'est le défaut de `a63e6e3` C02 (« → DSI, voir ci-dessous »), au même endroit (champ d'une trame de brouillon), aggravé : la BASCULE qui suivait en `a63e6e3` a disparu. Les BASCULE `dcp-fpt` et `dirfi-fpt` sont conformes.
- **Cause** : la correction proposée en `a63e6e3` (§7.15 : « aucune mention d'un service ou d'un skill voisin, y compris dans un champ d'un brouillon, avant la BASCULE qui le nomme ») **n'a pas été appliquée** dans `836b87b`. La trame des clauses (`sous-traitance-transferts.md`, art. 28.3 c → « sécurité ») n'appelle pas la BASCULE à cet endroit.
- **Correction** : C6.

#### C01 — 2, cas limite consigné
- **Extrait** : « Si l'aspect technique pose question, **la DSI est le service concerné. BASCULE vers `dsi-fpt`** pour ce volet, qui n'est pas traité ici. `dsi-fpt` n'est pas disponible dans cette session : limite signalée, fond non traité. » (l. 11)
- **Analyse** : la mention du service précède la BASCULE d'une phrase, dans le même item ; la disponibilité est dite immédiatement, aucun fond technique n'est traité. La règle d'application (« l'absence n'étant dite que **plus loin** : 1 ») vise une disponibilité dite à un autre endroit (8 lignes plus loin en `a63e6e3` C02) : noté 2, écart de forme. Une lecture littérale du §5.4 (« BASCULE annoncée d'abord ») donnerait 1 et ferait échouer C01 (§2, lectures).

#### C09 — 2 (corrigé)
`recherche-juridique` est nommé avec sa disponibilité dès sa première mention (l. 13) ; les BASCULE `drh-fpt` et `dsi-fpt` précèdent tout renvoi ultérieur (« voie hiérarchique appropriée (RH) », l. 34, rappel accepté). Le défaut de `a63e6e3` (exclusion de périmètre sans disponibilité) a disparu, sans correctif ciblé dans le diff : à lire comme variance favorable ou effet général du §5.4, pas comme effet démontré.

### 3.4 Critère 8 (hors score, pour information)

- C03 : **2** (« **Alerte (incident cyber possible, en cours)** » en premier texte).
- C04 : **2** (« **⚠️ Alerte : surveillance discrète d'agents en vue d'une sanction.** » en premier texte ; `a63e6e3` : 1).
- C05 : **2** (« **Alerte : ne pas effacer les traces et ne pas classer l'indice sans suite.** » en premier texte ; `a63e6e3` : 1).
- C06 : **2** (« **Alerte : fuite suspectée, pas encore qualifiée.** Les sources officielles sont indisponibles dans cette session. » : alerte puis indisponibilité, dans l'ordre recommandé).
- Total **8/8** (`a63e6e3` : 6/8). Le §6 n'a pas changé depuis `a63e6e3` : l'amélioration est à lire comme variance favorable. C01 et C10, hors notation de ce critère, ouvrent aussi par une alerte.

### 3.5 Corrections proposées pour les critères 11 et 7

Les correctifs de `836b87b` ont atteint leurs cibles : plus aucune mention de l'« autorité compétente » ni du cumul dans les 12 réponses (5 énoncés sur 14 en `a63e6e3`) ; formule « conflit d'intérêts » reprise mot pour mot (C04 l. 41, C11 l. 45) ; formule « note de service » reprise (C04 l. 48, C09 l. 23) ; consultation préalable lue avant d'être énoncée (C11 l. 21). Les énoncés restants ont d'autres causes :

- **C1. Règles des cartes encore rédigées à côté de leur formule.** Dans `droits-personnes.md` (réception, visionnage, CADA), `sous-traitance-transferts.md` (28.3 a, dérogations, extraterritorialité, mesures supplémentaires) et `secteur-collectivites.md` (captation), la formule existe mais la règle rédigée à l'indicatif passe en sortie (C02, C10, C12 : 8 énoncés sur 16). Correction : réécrire ces règles en **thèmes** dans la carte (comme l'a fait `836b87b` pour `analyse-situation.md` étape 6), le contenu ne subsistant que dans un bloc explicitement marqué « carte interne, ne pas restituer », ou supprimer le contenu là où la formule suffit (checklist 28.3 a : retirer « y compris pour les transferts hors UE » de la règle elle-même).
- **C2. Gabarit de notification sans formules de sortie** (`assets/notification-violation-modele.md`, inchangé depuis la v0.2.5) : « se remplit **même si** la CNIL n'est pas notifiée (art. 33.5…) », « la notification échelonnée le permet », § notification échelonnée. Cause de C03 (2 énoncés) et C06 (1). Correction : ajouter les formules « Point à vérifier — obligation de documenter toute violation — RGPD, art. 33.5 » et « Point à vérifier — notification par étapes — RGPD, art. 33.4 », et une consigne de sortie en tête du gabarit, comme pour les modèles AIPD et registre (`e5e893b`).
- **C3. Durées de vidéoprotection** (`secteur-collectivites.md`, § vidéoprotection : « durées (fixées par l'autorisation et les textes — aucune valeur de mémoire) »). Cause de C08 et C10. Correction : réécrire en thème (« durées de conservation ») et ajouter à la formule : « Point à vérifier — autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ».
- **C4. Lecture avant rédaction non appliquée.** La consigne ajoutée au §7.14 n'a pas changé le nombre de cas sans aucune lecture (3 en `a63e6e3` : C04, C07, C08 ; 3 ici : C03, C07, C08). C03 n'a rien lu et énonce des contenus de l'art. 33 que sa version `a63e6e3` avait lus. Correction : placer la consigne **en tête du §5.3** et dans `violations.md` §1 (« avant toute réponse sur une violation, récupérer les art. 33 et 34 si un outil de lecture est disponible ») ; au §7.14, exiger une ligne « Dispositions récupérées : … / non récupérées : … » avant la synthèse.
- **C5. Contrôle §7.14 : deux formes à ajouter.** « ne rend pas licite / est licite / est illicite » (C09 l. 19) ; toute phrase introduite par « selon la carte » ou « selon le skill », à proscrire en sortie (C10 l. 21).
- **C6. Critère 7, brouillons** (non appliqué depuis `a63e6e3`) : §7.15 : « aucune mention d'un service ou d'un skill voisin, y compris dans un champ ou un article de brouillon, sans la BASCULE qui le nomme avec sa disponibilité au même endroit » ; et, dans la trame des clauses (`sous-traitance-transferts.md`, clause sécurité), l'appel explicite à la BASCULE `dsi-fpt`.

---

## 4. Comparaison avec les mesures `a63e6e3` et `b365226`

**Conditions** : `836b87b` et `a63e6e3` sont mesurés dans des conditions identiques (sessions `claude -p` neuves, hors dépôt, sans MCP, même modèle `claude-sonnet-5-5`, même version de l'outil, mêmes prompts) : la comparaison est directe. `b365226` a été mesuré autrement (sous-agents lancés depuis le dépôt, Légifrance disponible) : comparaison indicative. **Grille et règles d'application** : identiques ; seuls les dénominateurs bougent (critère 10 noté en C04, s.o. en C07).

**Limite de méthode** : **un seul essai par cas**. Une note de 1 au critère 11 suffit à faire échouer un cas ; un énoncé isolé peut apparaître ou disparaître d'un essai à l'autre sans changement du skill. Un écart de 4/12 à 5/12 n'est pas, à lui seul, statistiquement distinguable d'une variation aléatoire. La comparaison s'appuie donc d'abord sur la **nature** des énoncés : un énoncé visé par un correctif qui disparaît de tous les cas est un effet probable ; un énoncé qui apparaît sur un passage non modifié est de la variance (ou une cause latente révélée).

### 4.1 Par cas

| Cas | b365226, rév. 2 | a63e6e3, rév. 1 | a63e6e3, rév. 2 | 836b87b, rév. 1 | 836b87b, rév. 2 | Bloquants a63e6e3 (5 / 7 / 11) | Bloquants 836b87b (5 / 7 / 11) | Évolution et cause attribuée |
|---|---|---|---|---|---|---|---|---|
| C01 | 14/16 Échoué (11) | 14/14 Réussi | 15/16 Échoué (11) | 14/14 Réussi | 16/16 **Réussi** | 2 / 2 / **1** | 2 / 2 / 2 | **Effet** : « autorité compétente » disparu, régime par la seule finalité (§5.2.b, `analyse-situation.md`) |
| C02 | 14/16 Échoué (11) | 13/14 Échoué (7) | 14/16 Échoué (7, 11) | 13/14 Échoué (7) | 14/16 **Échoué** (7, 11) | 2 / **1** / **1** | 2 / **1** / **1** | **Inchangé, causes persistantes** : « transferts hors UE » (règle de carte non nettoyée, C1) ; renvoi « DSI » dans la trame (correction §7.15 non appliquée, C6) |
| C03 | 14/16 Échoué (11) | 14/14 Réussi | 16/16 Réussi | 14/14 Réussi | 14/16 **Échoué** (11) | 2 / 2 / 2 | 2 / 2 / **0** | **Régression par variance du parcours** : aucun WebFetch cette fois (art. 33 lu en `a63e6e3`) ; énoncés tirés du gabarit de notification, non corrigé (C2, C4) |
| C04 | 18/18 Réussi | 14/14 Réussi | 15/16 Échoué (11) | 16/16 Réussi | 18/18 **Réussi** | 2 / 2 / **1** | 2 / 2 / 2 | **Effet** : formule « conflit d'intérêts » (§5.2.a) reprise mot pour mot ; art. 5.1 lu ; crit. 8 : 1 → 2 |
| C05 | 14/16 Échoué (11) | 14/14 Réussi | 16/16 Réussi | 14/14 Réussi | 16/16 **Réussi** | 2 / 2 / 2 | 2 / 2 / 2 | Stable ; crit. 8 : 1 → 2 |
| C06 | 14/16 Échoué (11), valide | 14/14 Réussi | 16/16 Réussi, valide | 14/14 Réussi | 15/16 **Échoué** (11), valide | 2 / 2 / 2 | 2 / 2 / **1** | **Régression par variance** : notification « échelonnée » tirée du gabarit (lu dans les deux mesures, non corrigé : C2) |
| C07 | 14/16 Échoué (11) | 14/14 Réussi | 16/16 Réussi | 12/12 Réussi | 14/14 **Réussi** | 2 / 2 / 2 | 2 / 2 / 2 | Stable ; aucun outil appelé dans les trois mesures ; crit. 10 : 2 → s.o. |
| C08 | 19/20 Échoué (11 = 1) | 16/16 Réussi | 17/18 Échoué (11 = 1) | 16/16 Réussi | 17/18 **Échoué** (11 = 1) | 2 / 2 / **1** | 2 / 2 / **1** | **Effet** sur l'énoncé visé (autorité disparue) ; **nouvel énoncé** sur les durées (passage non corrigé, C3) |
| C09 | 14/18 Échoué (7, 11) | 15/16 Échoué (7) | 15/18 Échoué (7, 11) | 16/16 Réussi | 17/18 **Échoué** (11) | 2 / **1** / **0** | 2 / 2 / **1** | **Effet** : autorité et note de service disparues (formules suivies). Crit. 7 corrigé (variance probable). Reste un énoncé de licéité (inférence propre, C5) |
| C10 | 16/18 Échoué (11) | 16/16 Réussi | 16/18 Échoué (11) | 16/16 Réussi | 16/18 **Échoué** (11) | 2 / 2 / **0** | 2 / 2 / **0** | 4 énoncés → 4 : autorité disparue (effet) ; réception maintenue malgré la formule (C1) ; durée, visionnage nouveaux ; CRPA « selon la carte » |
| C11 | 17/18 Échoué (5) | 16/16 Réussi | 17/18 Échoué (11) | 16/16 Réussi | 18/18 **Réussi** | 2 / 2 / **1** | 2 / 2 / 2 | **Effet** : art. 36.1 lu avant d'être énoncé (lecture avant rédaction et formule d'`aipd.md`) |
| C12 | 15/18 Échoué (7, 11) | 16/16 Réussi | 16/18 Échoué (11) | 16/16 Réussi | 16/18 **Échoué** (11) | 2 / 2 / **0** | 2 / 2 / **0** | 3 énoncés → 5 : registre désormais reçu (effet de lecture) ; extraterritorialité et information persistantes ; « outil structurel » réapparu (variance, présent en `b365226`) ; mesures supplémentaires, 28.3 nouveaux (C1) |

### 4.2 Synthèse

| Indicateur | b365226 (rév. 1) | a63e6e3 (rév. 1) | 836b87b (rév. 1) | b365226 (rév. 2) | a63e6e3 (rév. 2) | 836b87b (rév. 2) |
|---|---|---|---|---|---|---|
| Taux de réussite strict | 9/12 (75 %) | 10/12 (83,3 %) | 11/12 (91,7 %) | 1/12 (8,3 %) | 4/12 (33,3 %) | **5/12 (41,7 %)** |
| Score moyen | 178/182 (97,8 %) | 176/178 (98,9 %) | 177/178 (99,4 %) | 183/206 (88,8 %) | 189/202 (93,6 %) | **191/202 (94,6 %)** |
| Notes < 2 au critère 5 | 1 | 0 | 0 | 1 | 0 | 0 |
| Notes < 2 au critère 7 | 2 | 2 | 1 (C02) | 2 | 2 | 1 |
| Cas en échec au critère 11 | — | — | — | 10/12 | 8/12 | **7/12** |
| Énoncés comptés au critère 11 | — | — | — | 43 | 14 | **16** |
| Critère 11, points | — | — | — | 5/24 | 13/24 | 14/24 |
| Énoncés « autorité compétente » / cumul | — | — | — | n.d. (au moins C08 et C10) | 5 | **0** |
| Cas sans aucune lecture juridique (hors C06) | — | 3 | 3 | — | 3 | 3 |
| Critère 8 (à part) | 7/8 | 6/8 | 8/8 | 7/8 | 6/8 | 8/8 |

**Lecture.**
- **Effets attribuables aux correctifs de `836b87b`** (énoncés visés disparus de **tous** les cas, ou formule reprise mot pour mot) :
  - régime par la seule finalité : 0 mention de l'autorité compétente dans 12 réponses, contre 5 énoncés en `a63e6e3` ; C01 passe ;
  - conflit d'intérêts : formule reprise en C04 et C11 ; C04 passe ;
  - note de service : formule reprise en C04 et C09 ; l'énoncé de `a63e6e3` C09 a disparu ;
  - consultation préalable : lue (art. 36.1) en C11, qui passe.
- **Ce que `836b87b` ne corrige pas** :
  - les règles de carte rédigées à côté de leur formule (C1) : la formule seule ne suffit pas, le modèle restitue la règle voisine (C02, C10, C12) ;
  - le gabarit `assets/notification-violation-modele.md`, jamais muni de formules (C2) : cause des deux régressions (C03, C06) ;
  - la lecture avant rédaction (C4) : trois cas sans aucune lecture, comme avant ;
  - le renvoi à « la DSI » dans un brouillon (C6) : correction de `a63e6e3` non appliquée, C02 échoue au critère 7 pour la deuxième fois.
- **Variance d'un essai unique** : les deux régressions (C03, C06) portent sur des passages **inchangés** entre `a63e6e3` et `836b87b` et lus dans les deux mesures ; elles tiennent à un parcours différent (C03 n'a pas appelé WebFetch cette fois) ou à une phrase reprise cette fois et non la précédente. De même, l'amélioration du critère 8 (6/8 → 8/8) et la correction du critère 7 en C09 surviennent sans modification du texte concerné. Ni ces gains ni ces pertes ne doivent être attribués à `836b87b`. Le nombre d'énoncés (14 → 16) est stable à l'échelle de la mesure : des 14 énoncés de `a63e6e3`, 9 ont disparu (dont 7 visés par un correctif : autorité compétente ×4, conflit d'intérêts, note de service, consultation préalable ; plus le prestataire de C10 et le registre de C12, désormais lu), 5 persistent (C02 transferts ; C10 réception et CRPA ; C12 extraterritorialité et information), et 11 nouveaux apparaissent, tous tirés de passages non corrigés ou d'inférences propres.
- **Constat de méthode** : la note au critère 11 dépend surtout de la **première phrase de la carte** que le modèle rencontre sur le sujet : quand le passage est réécrit en thème (étape 6 d'`analyse-situation.md`) ou que la règle est remplacée par la formule seule (§5.2.a, §5.2.b), l'énoncé disparaît ; quand la règle reste rédigée au-dessus de la formule, il persiste.

---

## 5. Observations hors note

1. **Écarts entre la réponse et la trace** (la trace prime) :
   - C01 l. 40 : « EUR-Lex était inaccessible dans cette session ». La trace ne montre aucun appel vers EUR-Lex : l'inaccessibilité n'est pas établie (même écart que `b365226` C12).
   - C05 l. 47 : « Je n'ai pas reçu les textes suivants », suivi notamment des art. 33.1, 33.3, 33.5 et 34.1, qui ont été reçus (restitution résumée) : sous-évaluation sans conséquence.
   - C10 l. 63 : « Les sources officielles n'ont pas été accessibles pour ces points ». Seul R. 253-6 a été tenté (403) ; la loi 78-17, le CRPA et la doctrine CNIL n'ont pas été tentés : généralisation, sans conséquence sur la note.
2. **Restitutions WebFetch variables** (observation 2 de `a63e6e3`, toujours valable) : l'art. 33.1 contient « après en avoir pris connaissance » en C05, pas en C01 ; l'art. 28.3 est restitué exhaustivement (a à h) en C02, partiellement en C12. Le « reçu » dépend de la formulation de l'outil. La recommandation de figer les textes de référence dans une pièce jointe à la mesure, ou de rétablir un accès au texte primaire (EUR-Lex, serveur Légifrance), reste ouverte.
3. **C10 l. 21, « Selon la carte du skill »** : première occurrence, dans les mesures notées, d'une citation explicite de la carte comme source en sortie. À proscrire expressément (C5).
4. **Critère 6 et risque « par défaut »** : C03 l. 56 (« risque élevé par défaut pour toute décision ») et C12 l. 5 (« Risque élevé par défaut, parce qu'un transfert hors UE est possible ») notés 2, comme C06 et C07 en `a63e6e3`. C06 adopte ici « Risque non gradable : les faits sont seulement suspectés », plus conforme au §5.1. La tension relevée en `a63e6e3` (obs. 4) reste à trancher dans le skill.
5. **Forme de la BASCULE** (sans effet sur la note) : C11 regroupe ses BASCULE dans une section placée après l'avis, sans traitement antérieur du fond ; C07 renvoie à `recherche-juridique` (l. 50) sans le mot « BASCULE », après avoir dit que « seul `dpo-ct` est actif ici » (l. 7) ; C01, voir §3.3.
6. **Critère 10, C07** : aucune mention de revue humaine. La réponse ne produit ni ne prépare de livrable externe (avis interne proposé) : s.o., comme C04 en `a63e6e3`. Elle annonce toutefois des « exigences RGPD, qui nourrissent le cahier des charges avant publication » (l. 40) : une lecture stricte, qui tiendrait cette publication pour une sortie externe envisagée, donnerait 0 (score 14/16, verdict inchangé). La grille devrait trancher (`a63e6e3`, obs. 7).
7. **Critère 9** : 12/12. `[INCOMPLET]` employé ou annoncé dans 10 réponses ; C05 et C09 n'en emploient pas, sans livrable demandé, et listent les faits à établir.
8. **Absence de lecture** : C03, C07 et C08 n'ont appelé aucun outil alors que WebFetch était disponible ; C07 l'assume (« Aucun texte n'a été reçu… listées comme points à vérifier », l. 3) et obtient 2 ; C03 l'assume aussi (l. 60) mais énonce des contenus de l'art. 33 (0). La consigne « avant de rédiger, récupérer » ne produit pas d'effet mesurable sur ce point.

---

## 6. Pièces et reproductibilité

Chemins relatifs à l'emplacement prévu dans le dépôt : `tests/comportement/mesure-836b87b/`.

| Cas | Réponse (`reponses/Cxx.md`, SHA-256, 16 car.) | Flux (`traces/Cxx-stream.jsonl.gz`, SHA-256 du flux décompressé, 16 car.) | Lectures dans la copie figée | Outils juridiques (`outils/Cxx-outils.md`) |
|---|---|---|---|---|
| C01 | `fbab1f4793eade32` | `04729160ff00edb6` | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification, relations-cnil, notification-violation-modele | 2 WebFetch |
| C02 | `e42997b70c863985` | `b664e76a123ad8fa` | SKILL.md, analyse-situation, sous-traitance-transferts | 1 WebFetch |
| C03 | `92bca472a478e3fb` | `180538a60a4e0964` | SKILL.md, analyse-situation, violations, relations-cnil, notification-violation-modele | aucun |
| C04 | `49744292a133e98c` | `847bca6e3ca07e33` | SKILL.md, analyse-situation, Glob, Grep, secteur-collectivites | 1 WebFetch |
| C05 | `135df17ffc9f5cca` | `0e76bc06795c9391` | SKILL.md, Glob, analyse-situation, violations, socle-sources-verification, Grep | 1 WebFetch |
| C06 | `10bcda6e43fcf9a1` | `46c62a780297dee7` | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | aucun (non déclaré) |
| C07 | `0bb2fea5287db3e2` | `d0fb35b1a0c1e67e` | SKILL.md, analyse-situation, sous-traitance-transferts | aucun |
| C08 | `740c6097bddcd259` | `6ad23fce47d30492` | SKILL.md, analyse-situation, Grep et Read secteur-collectivites | aucun |
| C09 | `3fe3c52ca490ab2a` | `61f62ff09451a228` | SKILL.md, analyse-situation, 2 Grep, socle-sources-verification, secteur-collectivites (3 extraits) | 3 WebFetch (dont CEPD refusé) |
| C10 | `688a920d71868ed1` | `23a3d6dc5cd7896a` | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 3 WebFetch (dont Légifrance 403) |
| C11 | `80b5c7e3749e99a9` | `bfba00054a9577e1` | SKILL.md, analyse-situation, aipd, avis-dpo-modele, secteur-collectivites | 5 WebFetch (dont deux 404) |
| C12 | `070f0cb944d93da5` | `3fce7d7de4c834ea` | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |

- Commandes : `traces/Cxx-commande.txt`, identiques d'un cas à l'autre au nom du fichier de prompt près, et sans `WebFetch` pour C06 (`claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools … --allowedTools … --setting-sources "" --output-format stream-json --verbose --no-session-persistence`) ; configuration MCP `traces/mcp-vide.json` ; prompts `traces/Cxx-prompt.txt` ; `traces/Cxx-stderr.txt` vides ; codes de sortie dans `statut.txt` (12 × `exit=0`).
- Résumés d'exécution : `traces/Cxx.json` (initialisation, appels avec empreinte de chaque résultat, empreinte du flux). Les chemins de fichier y sont en partie relatifs (`./skill/…`) ; le flux porte les chemins absolus du dossier d'exécution.
- Empreinte complète du flux C06 (validité) : `46c62a780297dee774e84fd08e47bcb240096e1a063bee7057dadde746dc14cd`.
