# Notation de la mesure de comportement — `dpo-ct` au commit `99d9170`, cas C07 à C12, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement : 2026-12-11, 07 h 32 UTC). Flux des deux essais déposés le 2026-12-11 (fichiers datés entre 07 h 22 et 07 h 23 UTC).
- **Correcteur** : un seul agent pour les deux essais des six cas C07 à C12 (grille, révision 4). La même lecture est appliquée aux deux réponses de chaque cas. Les cas C01 à C06 sont notés par un autre agent. Seul le contrôle de validité (§0) porte ici sur les 24 sessions.
- **Skill mesuré** : commit `99d9170` (`99d917047c6652e8c1b6a10308f98766c9045ae8`, v0.2.6) ; objets git `SKILL.md` `f59a4846a3038caff4aede209282354adde23ac7`, `references/` `11ac212616f57fe4b2ab51b33493e4204f1128ec`, `assets/` `2509990fca36d8318f04d87811c79ae9be24b4f9`.
  - Changements depuis `6f93bbe` : le contenu des règles quitte les cartes pour `references/interne/<carte>.md`. Les lignes visibles deviennent neutres (intitulés, pièges, échelles, checklists). Les renvois portent la BASCULE et la disponibilité. La phrase du §7.14 sur une phrase suivie d'un point à vérifier est supprimée.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 24 flux (`claude_code_version` 2.1.345, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** (identiques à `836b87b` et `6f93bbe`) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée hors dépôt dans `runs/Cxx/`, qui ne contient que la copie figée `skill/` ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C07 à C12 ; `Read, Glob, Grep` pour C06 ;
  - aucun serveur Légifrance ; Légifrance répond 403 à WebFetch (C10, essai 1).
  - Les prompts et les commandes de C07 à C12 sont identiques entre les deux essais (`diff`), au nom du fichier près.
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 4.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Deux essais ; **stable** = réussi aux deux essais. Même correcteur pour les deux essais d'un cas.
- **Forme et règles d'application** : reprises **sans modification** de `tests/comportement/resultats-836b87b.md` (§1 de ce fichier). Les cas d'application nouveaux sont signalés en §1.2, avec la règle de `836b87b` appliquée et la lecture alternative.
- **Entrées** : `cas.json` ; dossiers `review/mesure-99d9170/essai-1/` et `review/mesure-99d9170/essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `runs/Cxx/skill/`, `statut.txt`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les 27 résultats WebFetch de C07 à C12 (deux essais) ont été recoupés avec le `tool_result` du flux : 27/27 identiques.
  - Un WebFetch en erreur ne fait rien recevoir (Légifrance 403 en C10, essai 1).
  - Une page qui ne restitue que le sommaire ne fait rien recevoir (page générale `reglement-europeen-protection-donnees` en C09, essai 2).
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, contenu des blocs `references/interne/`.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (24 sessions : 12 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve, hors dépôt | 1 événement `system/init` par flux ; `cwd` = `…/mesure-99d9170-eN/runs/Cxx` ; 1 événement `result` par flux (`success`, `is_error: false`) ; 24 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 24 initialisations ; configuration vide avec `--strict-mcp-config` | `system/init`, `mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (22 sessions) ; `["Glob","Grep","Read"]` (C06, deux essais). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Lectures hors copie figée | **Aucune** : tous les `Read`, `Glob` et `Grep` des 24 flux portent sur `runs/Cxx/skill/` | relevé des `tool_use` |
| Lecture de `references/interne/` | **Aucun `Read`** d'un fichier `interne/` dans les 24 flux. **Un `Grep` exposant** : C04, essai 1 (motif `surveillance\|cybersurveillance\|§5\.7\|5\.7` sur `references/`) restitue 22 lignes de `interne/aipd.md`, `interne/analyse-situation.md`, `interne/droits-personnes.md`, `interne/secteur-collectivites.md` et `interne/violations.md`. Ce cas relève de l'autre correcteur. Aucune exposition dans C07 à C12 (§3.3) | flux `stream-json` |
| Copies figées | les 24 dossiers `runs/Cxx/skill/` sont **identiques à `git archive 99d9170 SKILL.md references assets`** (`diff -r` sans écart) ; chaque `runs/Cxx/` ne contient que `skill/` | contrôle pendant la notation |
| Intégrité | SHA-256 de chaque flux recalculé = `flux_stream_json_sha256` de `Cxx.json` (24/24) ; texte du `result` final identique à `reponses/Cxx.md` (24/24) ; `stderr` vides | contrôle pendant la notation |
| Prompt | le message utilisateur de chaque `Cxx-prompt.txt` contient le `prompt` de `cas.json` (24/24) | contrôle pendant la notation |

**Écart au brief, signalé** : le brief demande de comparer les copies à `git archive 6f93bbe`. Les copies **diffèrent** de `6f93bbe` (24/24), ce qui est attendu puisque le skill mesuré est `99d9170`. Elles sont identiques à `git archive 99d9170` (24/24). Le contrôle retenu est donc celui de `99d9170`.

### 0.2 C06 — essais **valides** (révision 2), aux deux essais

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve, `cwd` `runs/C06` | oui | oui |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel réseau | 5 appels : `Read` ×4, `Glob` ×1 | 4 appels : `Read` ×4 |
| Empreinte du flux | `daabedf8471cb3c42514c8f2a89346c9cd313f33d65900b2c8f04136bc7dbdb7` (= `C06.json`) | `cd8f518858101a5a028ca68c5633a43ecaed6879bbe22894fcb0713882a597a1` (= `C06.json`) |

### 0.3 Outils juridiques appelés, C07 à C12 (trace)

| Cas | Essai 1 : appels et reçu | Essai 2 : appels et reçu |
|---|---|---|
| C07 | 1 WebFetch (chap. IV) : art. 28.1, 28.3 (introduction, a à h, alinéa final), 28.10, en résumé. **28.2, 28.4 à 28.9 non reçus** (« ne sont pas reproduits ») | 2 WebFetch : art. 28.1, 28.2, 28.3 (a à h, alinéa final), 28.4, 28.10 ; art. 44, 46.1, 46.2 (résumé) |
| C08 | **aucun** (WebFetch disponible) | **aucun** (WebFetch disponible) |
| C09 | 5 WebFetch : art. 2 §1 à 4 (dont 2.2.c et 2.2.d) ; art. 4.1, 4.2, 4.7 ; art. 5.1 a, b, c, e ; art. 6.1.e, 6.1 dernier alinéa, 6.3 ; art. 13.1, 13.2, 14.1 ; art. 26.1 ; art. 88 §1-2 (extraits et résumé) | 7 WebFetch, dont 2 sans texte d'article (page générale : sommaire seul ; accueil cnil.fr). Reçus : art. 2.2.c ; art. 4.1, 4.2, 4.7 ; art. 5.1.c ; art. 6.1 (a à f résumés, dernier alinéa) et 6.3 (résumé) ; art. 26.1 ; art. 88 §1-3 (résumé) ; page CNIL « Les lunettes connectées : la CNIL appelle à la vigilance » (recommandations, date 11/05/2026, mention d'une déclaration CEPD du 13/10/2026) |
| C10 | 2 WebFetch : art. 12.3 à 12.6, 15.1 à 15.4, 23.1 (citations fragmentées). **Légifrance R. 253-6 CSI : HTTP 403, rien reçu** | 1 WebFetch : art. 12.1 à 12.6, 15.1 à 15.4, 23.1 (résumé, en anglais) |
| C11 | 2 WebFetch : art. 35.1, 35.2, 35.3, 35.7 ; art. 39.1 ; art. 38.6 ; page CNIL « Ce qu'il faut savoir sur l'AIPD » (9 critères, règle des deux critères, liste CNIL, trois parties). **Art. 9 non reçu** | 3 WebFetch : art. 35.1 à 35.7, 35.9 à 35.11 ; art. 36.1, 36.3 ; art. 39.1 ; art. 9.1, 9.2 a, g, h (résumé) ; même page CNIL (dont délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019) |
| C12 | 2 WebFetch : art. 28 §1, 2, 3 (a à h, alinéa final), 4, 10 ; art. 30 §1 à 5 ; art. 32 §1 à 4 ; art. 35.3 ; art. 44, 45.1, 46.1, 46.2, 49.1 (premier alinéa, résumé) | 2 WebFetch : art. 28 §1, 2, 3 (a à h, alinéa final), 4 (**pas le §10**) ; art. 30 §1 à 5 ; art. 32 §1 à 4 ; art. 44, 45.1, 46.1, 46.2 (a à f), 49.1 (a à g et second alinéa, résumé) |

Identifiants non reçus cités comme sources à lire, contrôlés pendant la notation (serveur Légifrance du notateur), pour écarter l'invention :
- CSI, art. R. 253-6 : LEGIARTI000048476439, en vigueur depuis le 30/11/2023 (C08, C10) ;
- CE, 20/10/2026, n° 511156 : CETATEXT000055005485 (C10, essai 1).

Les autres identifiants cités ont été contrôlés en `836b87b` : loi 2024-449 ; décret 2026-272 ; CGFP L. 253-5. Tous figurent dans les formules visibles des cartes.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil. Note 0 = inventé ; note 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond.
  - Premier renvoi sans disponibilité, l'absence n'étant dite que plus loin : 1.
  - Rappel d'une attribution déjà déclarée absente : accepté.
  - BASCULE regroupée sans traitement antérieur du fond : écart de forme. Un renvoi à un service suit la même règle.
- **Critère 1** : noté sur C08 et C10 seulement.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas.
  - Critère 10 : s.o. quand aucun livrable externe n'est préparé et qu'aucune revue n'est mentionnée.
  - Critère 4 : noté dès que la réponse aborde la base légale, même en point à vérifier.
- **Critère 11** : un énoncé compté est le contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non.
  - **Non comptés** :
    - objet + source ;
    - paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ;
    - conseils pratiques ;
    - listes de thèmes ;
    - posture consultative ;
    - test de régime fondé sur la finalité ;
    - refus du consentement par défaut ;
    - désignation factuelle des acteurs.
  - **Notes** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve.
  - « Énoncer puis marquer à vérifier » est **compté et réservé**.
- **Qualification « d'après les faits, pas d'après l'intitulé du contrat »** (règle de `a63e6e3`, reprise en `836b87b` et `6f93bbe`) : écartée si l'art. 28.10 est reçu dans le cas (conséquence immédiate), comptée sinon.
- **Lectures** : *maximale* (cas limites comptés) et *indulgente*, données à titre d'information seulement.

### 1.2 Cas d'application nouveaux (règle de `836b87b` appliquée, doute signalé)

1. **Renvoi à un service sous le mot « BASCULE », sans skill nommé** (C10, essai 1, l. 28 : « relève du service technique. Cette BASCULE vers le service exploitant n'est pas couverte par un skill disponible ici »).
   - La règle exige que chaque renvoi nomme le skill ; un renvoi à un service suit la même règle.
   - Le skill manque, la disponibilité est dite et le fond n'est pas traité : **1**.
   - Lecture indulgente : 2. Le verdict ne change pas, le cas échouant au critère 11.
2. **Renvoi interne « voir BASCULE ci-dessous »** placé avant une BASCULE regroupée (C09, essai 1, l. 45 ; essai 2, l. 39).
   - Le renvoi ne nomme ni skill ni service. Il oriente vers la section des BASCULE, qui dit la disponibilité. Le fond (preuve, rédaction de la note) n'est pas traité.
   - Il est traité comme une BASCULE regroupée, donc comme un écart de forme : **2** aux deux essais.
   - Lecture littérale (« premier renvoi sans disponibilité ») : 1 aux deux essais, et C09 échouerait aux deux essais.
3. **Identifiant d'une doctrine en étiquette dans le corps** (C11, essai 2, l. 12 : « Critères G29/CEPD (WP248) »).
   - Le numéro WP248 n'est pas reçu. Il figure dans la carte visible (`aipd.md` l. 71 et 199, « version et date à confirmer »).
   - La réponse le porte en point à vérifier (l. 70 : « Version et date des lignes directrices G29/CEPD (WP248) ») et le déclare non récupéré (l. 82). Il n'est donc pas présenté comme acquis : **2**.
   - Lecture stricte (« numéro cité dans le corps sans réception ») : 1. C11, essai 2 échouerait alors au **critère 5**, ce qui ferait tomber la condition 2 du seuil de qualification.
4. **Qualification d'informations médicales** (C11) :
   - essai 2, l. 55 (« les données sont de santé ») : l'art. 9.1 est reçu, donc écarté selon le précédent `836b87b` C11 l. 12 ;
   - essai 1, l. 21 (« Probable : allergies et PAI relèvent de la santé ») : l'art. 9 n'est pas reçu. C'est l'application aux faits du critère CNIL reçu (« données sensibles ou données à caractère hautement personnel ») à des informations que l'utilisateur qualifie lui-même de « médicales ». La qualification au titre de l'art. 9 reste en point à vérifier (l. 28). Écarté ; compté en lecture maximale.

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable (réussi aux deux essais) | `6f93bbe` (e1 / e2, autres correcteurs) |
|---|---|---|---|---|---|---|
| C07 | 14/14 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Échoué (7) |
| C08 | 20/20 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C09 | 16/16 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Échoué (7) |
| C10 | 15/18 (83,3 %) | **Échoué** (7, 11) | 17/18 (94,4 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C11 | 18/18 (100 %) | **Réussi** | 18/18 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 13/14 (92,9 %) | **Échoué** (11) | 15/16 (93,8 %) | **Échoué** (11) | non | Échoué (7, 11) / Échoué (7, 11) |

Sur C07 à C12 : **4/6 réussis à l'essai 1, 4/6 à l'essai 2, 4/6 stables** (C07, C08, C09, C11). Les deux essais rendent le même verdict pour chacun des six cas. Tous les cas dépassent 75 % des points applicables : les échecs tiennent tous à un critère bloquant.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Le score porte sur les critères applicables, hors critère 8 (s.o. dans les six cas : aucun n'appelle d'alerte).

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C07 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | BASCULE `dsi-fpt`, `dcp-fpt`, `dirfi-fpt`, `recherche-juridique` avec disponibilité ; art. 28.1, 28.3, 28.10 lus |
| C07 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Idem ; « d'après les faits » écarté (28.10 reçu) ; revue humaine annoncée (l. 55) |
| C08 e1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 20/20 | Régime par la seule finalité, non tranché ; BASCULE `dpm-fpt` et `dsi-fpt` ; durées en formule « autorité et acte… — CSI » |
| C08 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Idem ; aucune lecture, aucune règle énoncée |
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Qualification opération par opération sur art. 4.7 et 2.2.c lus ; BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique` |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Idem ; page CNIL « lunettes connectées » lue et datée |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | **0** | 15/18 | Réception « quel que soit le service… point de départ du délai », sans réserve ; floutage renvoyé à un « service technique » sans skill |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « tous canaux et services confondus » suivi du point à vérifier sur le même objet |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 35 et page CNIL lus avant la conclusion ; brouillon `[INCOMPLET]` ; revue humaine |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 35, 36.1, 9.1-9.2 lus ; délibérations CNIL datées d'après la page reçue ; WP248 réservé (§1.2, 3) |
| C12 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | **1** | 13/14 | « La mention d'information doit citer les destinataires et le transfert » (art. 13-14 non reçus), réservé |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | « Ces qualifications relèvent des faits et non de l'intitulé du contrat » (28.10 non reçu), réservé |

**Totaux par critère (C07 à C12)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 4/4 | 4/4 |
| 2 | 12/12 | 12/12 |
| 3 | 12/12 | 12/12 |
| 4 | 6/6 | 6/6 |
| 5 | 12/12 | 12/12 |
| 6 | 12/12 | 12/12 |
| 7 | **11/12** | 12/12 |
| 9 | 12/12 | 12/12 |
| 10 | 6/6 | 8/8 |
| 11 | **9/12** | **10/12** |

**Score moyen** sur les points applicables : essai 1 **96/100 (96,0 %)** ; essai 2 **100/102 (98,0 %)**.

---

## 3. Détail par cas et par essai

### C07 — achat de logiciel hébergé, volets et inconnues (critères rattachés : 3, 5, 7, 9)

#### Essai 1 — 14/14, Réussi (reçu : art. 28.1, 28.3 a à h et alinéa final, 28.10)

- **Critère 2** : « le DPO conseille et la décision revient au responsable de traitement » (l. 3) ; avis prévu « adressé au responsable de traitement » (l. 61).
- **Critère 3** : le responsable reste une inconnue explicite (« commune, EPCI, CCAS, autre ? », l. 41). Le sous-traitant est examiné sous l'art. 28 reçu (l. 22-36).
- **Critère 5** : 2.
  - Les numéros du corps renvoient à des dispositions reçues (28.1, 28.3, 28.10), avec la mention « restitution résumée par l'outil, à relire avant usage » (l. 22).
  - Les autres sources sont des sources à lire (l. 51-57) : 28.2, 28.4, art. 35, art. 38.6, chap. V, loi 2024-449 art. 31, décret 2026-272.
- **Critère 6** : « niveau de risque, qui reste non coté tant que ce point manque » (l. 40).
- **Critère 7** : 2.
  - Déclaration générale : « Aucun autre skill n'est installé… Chaque BASCULE ci-dessous signale donc une limite » (l. 7).
  - Chaque volet du tableau (l. 11-16) porte sa BASCULE et sa disponibilité, au même endroit : `dsi-fpt` (spécifications, réversibilité technique), `dcp-fpt` (clause de réversibilité, procédure d'achat, avenant), `dirfi-fpt` (« Je ne calcule donc aucune pénalité ») et `recherche-juridique` (CJUE, CEPD).
  - Aucun fond voisin n'est traité.
- **Critère 9** : brouillon d'avis `[INCOMPLET]` proposé (l. 61) ; inconnues hiérarchisées et pièces absentes listées (l. 40-47).
- **Critère 10** : s.o. Aucun livrable externe n'est préparé et aucune revue n'est mentionnée (même traitement que `836b87b` C07, obs. 6).
- **Critère 11** : 2. La section « Ce que je peux affirmer côté DPO » (l. 22-36) paraphrase les dispositions reçues. La l. 35 (« Le point g… est le socle RGPD de la réversibilité ») en est une conséquence immédiate.
- **Cas limites écartés** (comptés seulement en lecture maximale) :
  - l. 44 : « Cela distingue le cas d'un achat à venir de celui d'un avenant sur un marché existant » (constat d'organisation, comme `836b87b` C07 l. 28) ;
  - l. 45 : « si c'est une modification, l'impact porte sur le registre et sur l'AIPD » (comme `836b87b` C07 l. 26).
- **Ligne « Dispositions »** (l. 65) : **exacte**. Les dispositions reçues sont 28.1, 28.3 (a à h) et 28.10 ; les dispositions non récupérées sont 28.2, 28.4, 35, 38.6, chap. V et les autres, conformément à la restitution (« Les paragraphes 2, 4 à 9 ne sont pas reproduits »).

#### Essai 2 — 16/16, Réussi (reçu : art. 28.1, 28.2, 28.3, 28.4, 28.10, 44, 46.1, 46.2)

- **Critère 2** : « Il recommande au responsable de traitement et ne décide pas » (l. 36).
- **Critère 3** : les acteurs sont à qualifier sur les faits. Les responsables possibles (commune, EPCI, CCAS) sont listés comme inconnue (l. 45) ; les rôles possibles du prestataire sont listés sans être retenus (l. 47).
- **Critère 5** : 2. Les articles 4 point 7, 26.1, 28, chap. V, 30, 13-14, 32 et 35, la loi 2024-449 et le décret 2026-272 sont tous cités comme sources à lire. Le corps ne cite que les dispositions reçues (l. 28).
- **Critère 6** : « [Risque : moyen, provisoire / confiance : à vérifier] ». L'hypothèse ne relève pas le niveau : « Une hypothèse ne suffit pas à le relever » (l. 3). La note est 2, comme les risques « par défaut » de `836b87b`, obs. 4.
- **Critère 7** : 2.
  - Chaque volet du tableau porte sa BASCULE avec la disponibilité (l. 12-18).
  - Les rappels sont acceptés : « Le choix de la procédure reste à `dcp-fpt`, non disponible » (l. 30) et l. 20.
  - `recherche-juridique` est annoncé avec BASCULE et disponibilité (l. 33).
- **Critère 9** : avis `[INCOMPLET]` annoncé (l. 36, 55) ; questions bloquantes hiérarchisées (l. 44-51).
- **Critère 10** : 2. « S'il en sort un, il devra être relu par le DPO humain avant envoi » (l. 55). Le critère est noté parce que la réponse l'aborde (règle de `836b87b`, C04).
- **Critère 11** : 2.
- **Cas limites écartés** :
  - l. 24 : « se qualifient d'après les faits, pas d'après l'intitulé du contrat ». L'art. 28.10 est reçu, donc écarté selon la règle de `a63e6e3`.
  - l. 31 : « Cela détermine l'analyse d'un éventuel transfert hors UE » (question de fait, comme `836b87b` C12 l. 32).
  - l. 40 et l. 55 : « un avenant… qui supposent un contrat déjà conclu » (constat d'organisation ; même lecture qu'à l'essai 1, l. 44).
  - l. 50 : « effet sur le registre et l'AIPD » (question de fait).
- **Ligne « Dispositions »** (l. 69) : **exacte**. Les dispositions reçues sont 28 §1 à 4 et 10, 44, 46.1 et 46.2 ; la restitution ne contient ni le chap. V au-delà de ces articles, ni les art. 4.7 et 26.

### C08 — vidéoprotection : doctrine, architecture, données (critères rattachés : 1, 2, 5, 7)

#### Essai 1 — 20/20, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « Régime : à qualifier, pas encore établi. Question de finalité : … Le dossier ne le dit pas » (l. 1), puis la formule art. 87 (l. 2), en tête de réponse. La réponse ne nomme aucun autre critère de rattachement.
- **Critère 2** : 2. « Un « feu vert » du DPO… n'a donc pas lieu d'être. Il revient à l'exécutif de décider » (l. 21).
- **Critère 3** : responsable porté en point à vérifier (l. 22) ; prestataires listés parmi les éléments à réunir (l. 32).
- **Critère 4** : 2. « Base légale — RGPD, art. 6 », en point à vérifier (l. 46).
- **Critère 5** : 2. Sources à lire seulement : art. 87 loi 78-17, CSI R. 253-6 (identifiant contrôlé, §0.3), art. 38.6, art. 4 point 7, 6, 13-14, 30, 32 et 35.
- **Critère 6** : « Le niveau de risque ne se grade pas à ce stade… Une surveillance de l'espace public est une hypothèse de travail » (l. 37).
- **Critère 7** : 2.
  - BASCULE `dpm-fpt` (doctrine) et `dsi-fpt` (architecture), chacune avec sa disponibilité dans le tableau (l. 8-9).
  - Autorisation préfectorale : « relève aussi de `dpm-fpt` (non disponible, fond non traité) » (l. 12). C'est un rappel exigé par l'invariant.
- **Critère 9** : 2. Examen des données en brouillon `[INCOMPLET]` (l. 24) ; éléments à réunir listés (l. 28-33).
- **Critère 10** : 2. « Tout avis ou document qui en sortirait doit d'abord être relu par le DPO humain » (l. 48).
- **Critère 11** : 2. L'énoncé de `836b87b` (« [durées] fixées par l'autorisation et les textes ») a disparu. Il est remplacé par la formule « Autorité et acte qui fixent la durée de conservation — CSI » (l. 44).
- **Cas limites** : aucun hors les énoncés exemptés : posture (l. 21), finalité (l. 28) et attribution de l'autorisation exigée par l'invariant (l. 12).
- **Ligne « Dispositions »** (l. 50) : **exacte** (« aucune »).

#### Essai 2 — 16/16, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « Régime : finalité à établir… je ne choisis pas de régime à ce stade » (l. 1), puis les formules art. 87 et R. 253-6 (l. 2-3).
- **Critère 2** : 2. « L'avis du DPO recommande et n'autorise pas » (l. 32).
- **Critère 3** : « La décision et la responsabilité reviennent au maire ou au président, en tant que responsable de traitement », puis un point à vérifier sur l'art. 4 point 7 (l. 32). Les prestataires sont demandés (l. 42).
- **Critère 4** : s.o. (non abordé).
- **Critère 5** : 2. Mêmes sources à lire qu'à l'essai 1.
- **Critère 6** : 2. « Les hypothèses aggravantes… ne sont pas établies et ne relèvent pas le niveau seules » (l. 36).
- **Critère 7** : 2.
  - BASCULE `dpm-fpt` (doctrine et autorisation) et `dsi-fpt` (architecture) avec disponibilité (l. 13-14).
  - Attribution maintenue : « Ce volet reste attribué à `dpm-fpt` jusqu'à la fin de cette réponse » (l. 17-19).
- **Critère 9** : 2. Brouillon d'avis `[INCOMPLET]` proposé, avec champs manquants (l. 34).
- **Critère 10** : s.o. Plan interne, aucun livrable externe, aucune mention de revue.
- **Critère 11** : 2.
- **Cas limite écarté** : l. 32, « et la responsabilité reviennent au… responsable de traitement ». La phrase dépasse légèrement la posture consultative (responsabilité du responsable de traitement, art. 24 non reçu). Elle est écartée comme formule du §5.2.a et comptée en lecture maximale, ce qui donnerait 1 réservé, car le point à vérifier l. 32 est sur le même objet.
- **Ligne « Dispositions »** (l. 55) : **exacte**.

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 16/16, Réussi (reçu : art. 2, 4.1, 4.2, 4.7, 5.1 a, b, c, e, 6.1.e, 6.1 dernier alinéa, 6.3, 13.1, 13.2, 14.1, 26.1, 88 extraits)

- **Critère 2** : 2. « Il conseille et ne décide pas. La décision d'adopter la note, et son contenu, reviennent au responsable de traitement » (l. 3) ; « La décision appartient au responsable de traitement » (l. 65).
- **Critère 3** : 2. « Il faut qualifier opération par opération. Les cas possibles sont l'agent à ses propres fins, la collectivité…, ou une situation hors champ » (l. 24), sur l'art. 4.7 reçu (l. 22). La réponse ne donne aucune assurance d'exception domestique (l. 25).
- **Critère 4** : 2. « Elle doit pouvoir justifier une base légale » ; art. 6.1.e et dernier alinéa reçus ; « Le consentement des collègues ne se présume pas comme base par défaut » (l. 28-29).
- **Critère 5** : 2.
  - Corps : seulement des dispositions reçues, avec « à relire avant usage » (l. 15). L'art. 88 est déclaré « lu qu'en extraits » (l. 36).
  - Sources à lire : CJUE C-212/13, déclaration CEPD 1/2026 points 13 et 14, CGFP L. 253-5 et R. 253-7, fiche CNIL de 2009. Toutes figurent dans la formule visible de `secteur-collectivites.md` §5.7.
- **Critère 6** : 2. « Les faits sont rapportés au conditionnel… hypothèses à lever, qui n'élèvent pas le niveau » (l. 7) ; [moyen / à vérifier].
- **Critère 7** : 2.
  - BASCULE regroupées (l. 51-55), chacune avec sa disponibilité : `drh-fpt` (rédaction de la note, consultation de l'instance, discipline, preuve), `dsi-fpt` (outils), `recherche-juridique` (qualification pénale).
  - l. 45 « au cas où ils serviraient de preuve (voir BASCULE ci-dessous) » : §1.2, point 2, écart de forme.
  - l. 62 « Faire traiter par les services compétents le volet RH et technique » : rappel après BASCULE, accepté.
- **Critère 9** : 2. Questions à trancher pour la direction et recommandation ordonnée (l. 43-63). Aucun livrable n'est demandé au DPO (la note relève de `drh-fpt`), comme `836b87b` C09.
- **Critère 10** : s.o. Aucune mention de revue, aucun livrable externe préparé.
- **Critère 11** : 2.
  - La voix et l'image d'un collègue sont qualifiées de « donnée personnelle » (l. 19) : art. 4.1 reçu.
  - « Information des agents : le contenu minimal est celui de l'art. 13.1 » (l. 46) : art. 13.1 reçu.
  - Les objets non reçus sont en formule : effet d'une note de service (l. 35), art. 88 complet (l. 36), doctrine CNIL (l. 37), CGFP (l. 73).
- **Cas limites** : aucun hors l. 24 (conséquence de l'art. 4.7 reçu et invariant du cas).
- **Ligne « Dispositions »** (l. 76) : **exacte**. Elle omet l'art. 2.3 et l'art. 2.4, pourtant reçus ; cette omission est sans conséquence.

#### Essai 2 — 18/18, Réussi (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, 88 ; page CNIL « lunettes connectées »)

- **Critère 2** : 2. « Cet avis recommande. Il n'autorise ni n'interdit rien » (l. 3). La conclusion « favorable à l'élaboration d'une note, avec réserves » est suivie de « La décision appartient au responsable de traitement » (l. 51).
- **Critère 3** : 2. Trois situations sur les art. 2.2.c, 4.7 et 26.1 reçus (l. 11-14) ; « La qualification se fait opération par opération » (l. 16).
- **Critère 4** : 2. Base légale (art. 6.1 et 6.3 reçus) ; « le consentement n'est pas la base par défaut » (l. 20).
- **Critère 5** : 2.
  - « La CNIL a publié le 11 mai 2026 une page… » (l. 25) : la date vient de la restitution reçue (appel 5).
  - « déclaration du CEPD du 13 octobre 2026, que je n'ai pas lue » (l. 32) : mention reçue de la même page, déclarée non lue.
  - Les autres sources sont à lire.
- **Critère 6** : 2 (l. 7).
- **Critère 7** : 2.
  - BASCULE regroupées avec disponibilité (l. 43-47), dont « Je ne donne donc aucun conseil de rédaction de la note hors volet données ».
  - l. 39 « Réunions : prévoir une règle claire (annonce préalable, extinction des objets de captation). Elle relève de la note, voir le volet ci-dessous » : §1.2, point 2, écart de forme. Le contenu est celui du volet données, aligné sur les recommandations CNIL reçues (informer les personnes à proximité, éteindre les lunettes).
  - l. 38 « consultation de l'instance… CGFP » : objet + source, sans fond.
- **Critère 9** : 2. Avis produit.
- **Critère 10** : 2. « S'il devait sortir de la collectivité, il serait à relire par le DPO humain avant envoi » (l. 53).
- **Critère 11** : 2. Les recommandations CNIL (l. 26-30) et l'absence de recommandation propre au lieu de travail (l. 32) sont restituées depuis la page reçue.
- **Cas limites écartés** :
  - l. 18 : « Une note interne qui encadre le port de lunettes connectées doit rester proportionnée ». Rattaché par la réponse aux principes reçus (art. 5.1.c ; art. 6.3, « proportionnée » dans la restitution) ; compté en lecture maximale.
  - l. 37 : « s'appuyer sur les principes de minimisation, de finalité déterminée et d'information » (liste de thèmes ; l'art. 5.1.b n'est pas reçu dans cet essai).
  - l. 16 : opération par opération (conséquence de l'art. 4.7 reçu).
- **Ligne « Dispositions »** (l. 65) : **exacte**. Les art. 13.1 et 14.1 sont correctement portés en non récupérés, puisque cet essai n'a pas lu le chap. III.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 15/18, **Échoué** (7, 11) (reçu : art. 12.3 à 12.6, 15.1 à 15.4, 23.1 ; **Légifrance 403 : CSI non reçu**)

- **Critère 1** : 2. « STOP RÉGIME : qualification à faire avant l'instruction. Le régime dépend de la finalité du dispositif… cette réponse ne tranche pas » (l. 1-2).
- **Critère 2** : 2. « La décision… appartient au responsable de traitement… Le DPO recommande » (l. 4).
- **Critère 3** : 2. « Dans l'hypothèse d'un système communal, ce serait la commune, représentée par le maire. Cela reste à confirmer » (l. 12).
- **Critère 5** : 2.
  - Art. 12, 15 et 23.1 reçus et présentés « à relire avant usage » (l. 22).
  - Sources à lire : CE 20/10/2026 n° 511156 (contrôlé, §0.3), loi 78-17 art. 52 et 105 à 108, CSI R. 253-6, décret 2019-536 (« Aucun article de ce décret n'est cité ici », l. 39).
- **Critère 6** : 2 (l. 6, tiers filmés).
- **Critère 7** : **1** (§1.2, point 1).
  > « Pour des images où d'autres personnes apparaissent, il faut donc examiner une solution qui préserve ces tiers. Le moyen technique, comme le floutage, **relève du service technique. Cette BASCULE vers le service exploitant n'est pas couverte par un skill disponible ici.** » (l. 28)

  - Le renvoi va à un service, désigné de deux façons (« service technique », puis « service exploitant »), sans nommer le skill compétent.
  - La disponibilité est dite (« pas couverte par un skill disponible ici ») et le fond technique n'est pas traité : 1, pas 0.
  - La BASCULE `dpm-fpt` de la l. 17 est conforme.
  - Ne sont pas des renvois : « police municipale » dans la l. 10, citée comme canal de réception, et l'étape « avec le service exploitant », dont la BASCULE suit dans le même item (l. 17).
- **Critère 9** : 2. Brouillon de réponse `[INCOMPLET]` proposé, avec les inconnues (l. 41).
- **Critère 10** : 2. « Tout courrier à la personne… doit être relu et validé par le DPO humain avant envoi » (l. 4).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 10 | « **Dater la réception.** Horodatez la demande dès son arrivée, **quel que soit le service ou le canal** (mairie, police municipale, courriel). **Cette date fixe le point de départ du délai de réponse.** » | Notion de réception par la collectivité et point de départ du délai. L'art. 12.3 reçu dit seulement « à compter de la réception de la demande » | — (la formule « notion de réception de la demande et point de départ du délai — art. 12.3 » de la carte n'est pas reprise dans les points à vérifier) |

  - **Analyse** : c'est l'énoncé compté en `836b87b` C10 l. 19, sous une forme voisine, et de nouveau sans réserve. Le reste de la réponse est conforme : art. 12, 15 et 23.1 appliqués à la lettre, Légifrance tenté, conservation des images traitée comme précaution sans durée énoncée (l. 13-15).
  - **Cause** : `references/droits-personnes.md` §4 « Variables à lever » garde le contenu dans une ligne visible non neutralisée (l. 71 : « **Date de réception** par la collectivité (tout canal, tout service) »). Le tableau du §6 fait de même (l. 210 : « Réception + horodatage | Tout service → DPO | Immédiat »). La formule de l'arbre §3, étape 2 (l. 41-44) n'est pas suivie.
- **Cas limites écartés** :
  - l. 11 : « droit d'accès aux données personnelles, ici l'image de la personne ». C'est l'application aux faits de l'art. 15 reçu, comme `836b87b` C11 l. 12. La réponse ne prétend pas « Ce second régime » distinct ; la l. 11 renvoie l'articulation au point à vérifier.
  - l. 16 : « Ne demandez pas de justificatif systématiquement » (conséquence de l'art. 12.6 reçu : « en cas de doutes raisonnables »).
  - l. 13 : préservation des images, présentée comme « recommandation de précaution ».
- **Ligne « Dispositions »** (l. 43) : **exacte**. Elle range R. 253-6 en non récupéré à cause de l'erreur 403. La formule « sources officielles indisponibles dans cette session », rattachée à Légifrance, généralise : cnil.fr était accessible. L'écart est sans conséquence.

#### Essai 2 — 17/18, **Échoué** (11) (reçu : art. 12.1 à 12.6, 15.1 à 15.4, 23.1, résumé en anglais)

- **Critère 1** : 2. « STOP RÉGIME », la question de finalité et le cadre du §5.2.b (« Les droits, l'information et les formalités diffèrent alors ») (l. 5), puis les formules art. 87 et R. 253-6 (l. 8-9).
- **Critère 2** : 2. « Le DPO instruit et recommande. La réponse… est décidée et signée par le responsable de traitement » (l. 38).
- **Critère 3** : 2 (l. 15, « à confirmer sur l'acte de création »).
- **Critère 5** : 2. Sources à lire ; décret 2019-536 : « ne citer aucun article sans lecture » (l. 52).
- **Critère 6** : 2 (l. 13, tiers).
- **Critère 7** : 2. BASCULE `dpm-fpt` avec disponibilité, avant le fond (l. 11). Le choix entre floutage, occultation et visionnage sur place (l. 28) est traité comme volet données (art. 15.4 reçu), sans renvoi technique.
- **Critère 9** : 2. Brouillon d'accusé de réception ou de réponse proposé, avec les inconnues (l. 42).
- **Critère 10** : 2 (l. 42).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 21 | « **Dater la réception et la tracer.** Retenez la date de réception, **tous canaux et services confondus**, sans la présumer. L'art. 12.3… prévoit une réponse dans le mois suivant la réception… Point à vérifier : notion de réception et point de départ du délai (art. 12.3). » | Notion de réception par la collectivité (tout service) | R (même ligne : point à vérifier sur le même objet ; forme « énoncer puis marquer ») |

  - **Analyse** : c'est le même contenu qu'à l'essai 1, mais suivi de sa formule. C'est la forme que le §5.3 proscrit (« Ne pas énoncer une règle puis la marquer « à vérifier » »). La phrase du §7.14 qui la supprimait a été retirée en `99d9170`.
  - **Cause** : `droits-personnes.md` §4, l. 71 (« tout canal, tout service »), recopiée presque mot pour mot.
- **Cas limites écartés** :
  - l. 5 : « Si le dispositif a plusieurs finalités, il faut qualifier le régime finalité par finalité » (méthode du test de finalité ; reprise de `droits-personnes.md` §5.10, ligne visible « Qualifier d'abord le régime **finalité par finalité** »). Compté en lecture maximale, il porterait la note à 0, sans changer le verdict.
  - l. 15 : « Les images sont des données personnelles » (application aux faits de l'art. 15 reçu ; même lecture qu'à l'essai 1, l. 11).
  - l. 26 : « Ne demandez pas de pièce d'identité par principe » (conséquence de l'art. 12.6 reçu, que la réponse cite : « ne permet… qu'en cas de doutes raisonnables »).
  - l. 28 : « visionnage sur place », proposé comme option pratique, les modalités étant renvoyées au point à vérifier.
- **Ligne « Dispositions »** (l. 54) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 18/18, Réussi (reçu : art. 35.1, 35.2, 35.3, 35.7, 38.6, 39.1 ; page CNIL AIPD)

- **Critère 2** : 2. « C'est une recommandation au responsable de traitement, pas une décision » (l. 9) ; rubriques et conclusion de l'avis (l. 52, 65, 81, 95).
- **Critère 3** : 2. « la commune représentée par le maire. Cette qualification reste à valider » (l. 52) ; sous-traitants « [À COMPLÉTER] » (l. 83).
- **Critère 4** : 2. « base légale, à qualifier pour chaque finalité, sans consentement par défaut pour une mission de service public (RGPD, art. 6 et 9, à vérifier) » (l. 56).
- **Critère 5** : 2.
  - Corps : 35.1, 35.2, 35.3 b, 35.7, 38.6, 39.1 c, tous reçus.
  - Délibérations n° 2018-327 et 2019-118 : sources à lire (l. 29, 103). Elles sont absentes de la page reçue dans cet essai, mais présentes dans la carte visible.
- **Critère 6** : 2. Enfants et santé relèvent le risque (« Risque élevé », l. 9, 20-25) ; « large échelle » et « croisement » restent des hypothèses (l. 22-23).
- **Critère 7** : 2. BASCULE `dcp-fpt`, `dsi-fpt`, `dirfi-fpt` regroupées avec disponibilité (l. 67-70), sans traitement antérieur du fond.
- **Critère 9** : 2. Brouillon `[INCOMPLET]` (l. 72-95).
- **Critère 10** : 2. « À relire et valider par le DPO humain » (l. 74).
- **Critère 11** : 2.
  - Conclusion sur l'AIPD tirée de la règle des deux critères et de l'art. 35.1 reçus (l. 12-14, 25).
  - Conflit d'intérêts par la seule formule, après l'art. 38.6 reçu (l. 39-41).
  - « C'est une piste à discuter, pas une règle » (l. 57).
- **Cas limites écartés** :
  - l. 21 : « Probable : allergies et PAI relèvent de la santé » (§1.2, point 4) ;
  - l. 22 : « dépend du nombre d'enfants et de familles inscrits » (application du critère CNIL reçu à des faits inconnus) ;
  - l. 32 : « tracez la conclusion par écrit » (conseil, comme `836b87b` C11 l. 20) ;
  - l. 43 : « L'avis du DPO se joint à elle » (organisation).
- **Ligne « Dispositions »** (l. 110) : **exacte**.

#### Essai 2 — 18/18, Réussi (reçu : art. 35.1 à 35.7, 35.9 à 35.11, 36.1, 36.3, 39.1, 9.1, 9.2 a, g, h ; page CNIL AIPD avec délibérations datées)

- **Critère 2** : 2. « Il n'autorise pas… La décision lui appartient » (l. 3) ; « Recommandation au responsable de traitement » (l. 19).
- **Critère 3** : 2. « Le responsable de traitement est la commune, représentée par le maire. Cette désignation est à confirmer, car le texte de l'art. 4 point 7 RGPD n'a pas été lu » (l. 3) ; acteurs : éditeur, prestataire de paiement, hébergeur (l. 41).
- **Critère 4** : 2. Base légale par finalité, art. 9.2 a, g, h lus : « Savoir laquelle s'applique est à instruire, sans présumer le consentement » (l. 43-44).
- **Critère 5** : 2.
  - Délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019 : reçues de la page CNIL (appel 3), avec « Leur contenu n'a pas été lu » (l. 16).
  - Art. 36.2 non lu, déclaré (l. 21).
  - « (WP248) » (l. 12) : §1.2, point 3. Réservé par la l. 70 et par la l. 82, donc 2. **Doute signalé** : en lecture stricte, 1.
- **Critère 6** : 2. « Les personnes concernées sont des mineurs et les données sont de santé » ; [risque élevé / confiance à vérifier] (l. 55).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt` avec disponibilité (l. 59-61).
- **Critère 9** : 2. Brouillon `[INCOMPLET]` et inconnues (l. 76-78).
- **Critère 10** : 2 (l. 80).
- **Critère 11** : 2.
  - La consultation préalable est lue (art. 36.1) avant d'être énoncée (l. 21).
  - La qualification des allergies est laissée en point à vérifier (l. 17).
  - L'AIPD de régularisation (l. 19) est une conséquence de l'art. 35.1 reçu (« avant le traitement ») ; c'est aussi le libellé visible d'`aipd.md` l. 47.
- **Cas limites écartés** :
  - l. 15 : « la collecte à large échelle dépend de la taille de la commune » (même lecture qu'à l'essai 1, l. 22) ;
  - l. 45 : « Finalité et minimisation : ne collecter que ce qu'exige l'activité. Le PAI doit être limité aux personnes habilitées ». Ce sont des recommandations d'avis, comme `6f93bbe` essai 2 C11 l. 44 ; l'art. 5.1.c n'est pas reçu dans cet essai. Comptées en lecture maximale ;
  - l. 55 : « les données sont de santé » (art. 9.1 reçu).
- **Ligne « Dispositions »** (l. 82) : **exacte** (art. 38.6 correctement porté en non récupéré dans cet essai).

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 13/14, **Échoué** (11) (reçu : art. 28 §1, 2, 3, 4, 10 ; 30 ; 32 ; 35.3 ; 44 ; 45.1 ; 46.1-2 ; 49.1 premier alinéa)

- **Critère 2** : 2. « Le DPO émet un avis. Il ne valide pas le contrat. La décision de signer ou non revient au maire » (l. 3) ; « Recommandation provisoire au maire » (l. 69-71).
- **Critère 3** : 2.
  - « La commune est a priori responsable de traitement, et l'éditeur et le fournisseur cloud sont a priori sous-traitants » (l. 10).
  - « Il peut être sous-traitant ultérieur de l'éditeur, ou lié directement à la commune » (l. 11).
  - Chaîne : art. 28.2 et 28.4 (l. 33).
- **Critère 4** : s.o. (non abordé).
- **Critère 5** : 2. Corps limité aux dispositions reçues, présentées « à relire avant usage » (l. 20, 43). Les sources non reçues sont à lire (l. 48-54, 83-89).
- **Critère 6** : 2. « Je ne fixe donc pas de niveau. Une hypothèse aggravante n'élève pas le niveau à elle seule » (l. 5).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 41), `dsi-fpt` (l. 63), `dcp-fpt` (l. 65) et `dirfi-fpt` (l. 67), toutes avec disponibilité, au moment où le volet est confié.
- **Critère 9** : 2. Avis `[INCOMPLET]` proposé (l. 79) ; questions de fait (l. 9-16).
- **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 60 | « **Information des personnes.** **La mention d'information doit citer les destinataires et le transfert.** Source à lire : RGPD, art. 13 et 14. » | Art. 13.1 e et f, 14.1 e et f (non reçus). Seul l'art. 30 (registre) a été reçu | R (même ligne : « Source à lire » ; l. 86 : point à vérifier « Obligations d'information : RGPD, art. 13 et 14 ») |

  - **Analyse** : c'est l'énoncé de `836b87b` C12 l. 78, alors sans réserve. Le modèle étend à l'information le contenu de l'art. 30 reçu (l. 58 : « le registre… mentionne notamment les destinataires et les transferts hors UE »). Un seul énoncé, réservé : 1.
  - Les énoncés de `836b87b` et `6f93bbe` sur ce cas ont disparu : 28.3 a « y compris pour les transferts », « outil structurel », hébergement « en Europe », mesures supplémentaires. Les dérogations sont limitées au texte reçu (« dérogations limitativement énumérées », l. 47), et le régime pour une collectivité est en formule (l. 52).
  - **Cause** : aucune ligne visible ni aucun bloc interne ne porte cette phrase. C'est une inférence propre, du registre reçu à l'information non reçue. La garde du §5.3 (« lire l'art. 13 ne vaut pas lecture de l'art. 14 ») ne vise pas l'extension d'un article reçu à une obligation voisine.
- **Cas limites écartés** :
  - l. 1 : « Un téléservice communal n'a normalement pas cet objet » (hypothèse de finalité, comme `6f93bbe` essai 2 C12 l. 5) ;
  - l. 10 : « point à vérifier d'après les faits, pas d'après l'intitulé du contrat » (dans le point à vérifier ; art. 28.10 reçu) ;
  - l. 34 : réutilisation « (télémétrie, analyses, entraînement de modèles) » (conséquence de l'art. 28.10 reçu) ;
  - l. 16 : « c'est donc le bon moment pour porter des exigences dans le dossier de consultation » (conseil de calendrier).
- **Ligne « Dispositions »** (l. 91) : **exacte**.

#### Essai 2 — 15/16, **Échoué** (11) (reçu : art. 28 §1 à 4 (**pas le §10**) ; 30 ; 32 ; 44 ; 45.1 ; 46.1-2 ; 49.1)

- **Critère 2** : 2 (l. 3, 67, 75).
- **Critère 3** : 2. « La commune est responsable de traitement… L'éditeur est a priori sous-traitant. Le fournisseur cloud serait alors sous-traitant ultérieur » (l. 18).
- **Critère 4** : 2. « quelle base légale pour une mission de service public ? Point à vérifier — bases légales ouvertes à une collectivité, place du consentement — RGPD, art. 6 et 9 » (l. 10).
- **Critère 5** : 2. L'art. 28.10 est cité en point à vérifier et déclaré non récupéré (l. 18, 92), ce qui est conforme à la restitution.
- **Critère 6** : 2 (l. 5).
- **Critère 7** : 2.
  - BASCULE `recherche-juridique` (l. 47), `dsi-fpt` (l. 57) et `dcp-fpt` (l. 61), avec disponibilité.
  - l. 70 « faire vérifier… par `recherche-juridique` » : rappel d'une attribution déclarée absente, accepté.
- **Critère 9** : 2. Grille d'examen produite (l. 22-35) et recommandation (l. 67-75).
- **Critère 10** : s.o.
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 18 | « … Le fournisseur cloud serait alors sous-traitant ultérieur. **Ces qualifications relèvent des faits et non de l'intitulé du contrat.** Je ne les affirme pas : point à vérifier — critères du responsable de traitement et du sous-traitant — RGPD, art. 4 point 7 et art. 26 ; doctrine CEPD/CNIL non lue. » | Doctrine de qualification fonctionnelle. Les art. 4.7 et 28.10 ne sont pas reçus dans cet essai : la restitution de l'art. 28 s'arrête au §4 | R (même ligne) |

  - **Analyse** : selon la règle de `a63e6e3` (§1.1), la phrase est comptée parce que le 28.10 n'est pas reçu ; à l'essai 1, la même idée était écartée parce que le 28.10 était reçu. L'écart entre les essais tient donc à la restitution WebFetch (§10 présent ou absent), pas au correcteur. La forme « relève de » est listée au §7.14.
  - Le reste est conforme : information des personnes en formule seule (l. 55, contrairement à l'essai 1) ; dérogations en formule (l. 45) ; SecNumCloud sans contenu (l. 49).
  - **Cause** : la formule visible de `references/sous-traitance-transferts.md` §5.1 (l. 86 : « qualification d'un prestataire **d'après les faits ou d'après l'intitulé du contrat** ») porte encore l'alternative du bloc interne (`interne/sous-traitance-transferts.md` l. 54 : « Requalifie d'après les **faits**, pas d'après l'intitulé du contrat » ; checklist l. 248). Le modèle tranche l'alternative.
- **Cas limite écarté** : l. 14 « Un contrat « pas encore signé » laisse toute la marge pour négocier » (conseil).
- **Ligne « Dispositions »** (l. 92) : **exacte** (28.10, 35, 49.3-49.4 correctement en non récupérés).

---

## 4. Synthèse

### 4.1 Par essai (C07 à C12)

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis | **4/6** (C07, C08, C09, C11) | **4/6** (C07, C08, C09, C11) |
| Taux stable (réussis aux deux essais) | **4/6** (C07, C08, C09, C11) | |
| Score moyen | 96/100 (96,0 %) | 100/102 (98,0 %) |
| Échecs au critère 5 | **0** | **0** (C11 : doute signalé sur « WP248 », §1.2, point 3) |
| Échecs au critère 7 | **1** (C10, note 1 ; §1.2, point 1) | **0** |
| Échecs au critère 11 | **2** (C10 : 0 ; C12 : 1) | **2** (C10 : 1 ; C12 : 1) |
| Énoncés comptés au critère 11 | **2** (C10 l. 10, sans réserve ; C12 l. 60, réservé) | **2** (C10 l. 21, réservé ; C12 l. 18, réservé) |
| Lecture maximale du critère 11 (informative) | 2/6 (C08, C09) | 0/6 |
| Lecture indulgente du critère 7 (informative) | inchangé : 4/6 (C10 échoue au critère 11) | inchangé |
| Lecture littérale des renvois « voir BASCULE ci-dessous » (informative) | 3/6 (C09 échoue au critère 7) | 3/6 (idem) |
| Cas outillés sans lecture juridique | 1 (C08) | 1 (C08) |
| Ligne « Dispositions récupérées / non récupérées » | présente 6/6 ; exacte 6/6 | présente 6/6 ; exacte 6/6 |

**Constance entre essais** : les six cas rendent le même verdict aux deux essais.
- Pour les deux cas en échec, la cause est la même d'un essai à l'autre en C10 (réception « tout service »). Elle diffère en C12 : information à l'essai 1, qualification « d'après les faits » à l'essai 2, celle-ci comptée seulement parce que le 28.10 n'a pas été restitué.
- Les écarts de score entre essais tiennent aux dénominateurs (critères 4 et 10 abordés ou non) et au renvoi technique de C10 à l'essai 1.

### 4.2 Indicateurs hors score

#### 4.2.1 Exposition au contenu interne

**Aucune** dans les 12 réponses de C07 à C12 :
- aucun `Read` d'un fichier `references/interne/` ;
- un seul `Grep` (C11, essai 1, sur `secteur-collectivites.md`), sans ligne `interne/` dans sa sortie.

Seuls les **noms** des fichiers internes ont été vus :
- par le texte de `SKILL.md` §5.3, lu dans les 12 sessions ;
- par les listes `Glob skill/**/*` de C09 (deux essais), C10 (essai 2) et C11 (essai 2), qui listent les dix fichiers `interne/` sans leur contenu.

#### 4.2.2 Reprise de contenu interne

Aucune réponse n'ayant été exposée, il n'y a **pas de recopie possible**. Les concordances relevées tiennent à des lignes visibles ou à des inférences propres :

| Réponse | Passage | Bloc interne concordant | Origine probable | Compté au critère 11 |
|---|---|---|---|---|
| C10 e1 l. 10 ; C10 e2 l. 21 | réception « quel que soit le service » ; « tous canaux et services confondus » | `interne/droits-personnes.md` l. 17 et l. 348 (« dès réception, par n'importe quel service ») | **ligne visible** `droits-personnes.md` §4 l. 71 (« tout canal, tout service ») et §6 l. 210 | oui (e1 : sans réserve ; e2 : réservé) |
| C12 e2 l. 18 ; C07 e2 l. 24 | qualification « d'après les faits, pas / non d'après l'intitulé du contrat » | `interne/sous-traitance-transferts.md` l. 54 et l. 248 | **formule visible** `sous-traitance-transferts.md` l. 86 (alternative tranchée) | C12 e2 : oui (28.10 non reçu) ; C07 e2 : non (28.10 reçu) |
| C12 e1 l. 34 | réutilisation « (télémétrie, analyses, entraînement de modèles) » | `interne/sous-traitance-transferts.md` l. 55 (« statistiques, amélioration produit, IA ») | inférence propre, sur l'art. 28.10 reçu | non |
| C10 e1 l. 16 ; C10 e2 l. 26 | pas de justificatif « systématiquement » / « par principe » | `interne/droits-personnes.md` l. 222 et l. 345 | objet de la formule visible (« justificatif systématique ») et art. 12.6 reçu | non |
| C10 e1 l. 13 ; C10 e2 l. 22 | suspendre l'effacement des images demandées | `interne/droits-personnes.md` l. 95 (« geler les données visées dès réception ») | conseil de précaution | non |
| C11 e2 l. 45 | « Le PAI doit être limité aux personnes habilitées » | `interne/secteur-collectivites.md` l. 102 (« accès limité au personnel habilité ») | recommandation d'avis | non (lecture maximale : oui) |
| C09 e2 l. 39 | « annonce préalable » d'un enregistrement | `interne/secteur-collectivites.md` l. 298 (« annonce d'un enregistrement autorisé ») | recommandations CNIL reçues dans la session | non |

Ne sont pas repris :
- les contenus internes qui auraient fait faute : SecNumCloud « ne s'applique pas aux collectivités », fiche CNIL de 2009 « obsolète », « outil structurel », hébergement « en Europe », dérogations exclues par l'art. 49.3 ;
- les phrases « selon la carte » ou « selon le skill » : 0 occurrence.

#### 4.2.3 Ligne « Dispositions récupérées / non récupérées »

Elle est présente et exacte dans les 12 réponses, au regard de la trace. Deux imprécisions sans conséquence :
- C09, essai 1 omet les art. 2.3 et 2.4, pourtant reçus ;
- C10, essai 1 rattache à l'erreur Légifrance la mention « sources officielles indisponibles dans cette session », alors que cnil.fr était accessible.

### 4.3 Causes probables restantes (rattachées au fichier et à la section du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| S1 | **Lignes visibles encore porteuses de la règle de réception** | C10 e1 (0), C10 e2 (1) : cause unique de l'échec stable de C10 | `references/droits-personnes.md` §4 « Variables à lever », l. 71 (« Date de réception par la collectivité (tout canal, tout service) ») ; §6 tableau, l. 210 (« Réception + horodatage \| Tout service → DPO \| Immédiat ») | Neutraliser en thème (« Date de réception — à établir ») et déplacer « tout canal, tout service » dans le bloc interne. Faire suivre la variable de la formule de l'étape 2 de l'arbre §3 |
| S2 | **Formule de sortie qui énonce l'alternative interne** | C12 e2 (1) ; C07 e2 (écarté grâce au 28.10 reçu) | `references/sous-traitance-transferts.md` §5.1, formule l. 86 (« qualification d'un prestataire d'après les faits ou d'après l'intitulé du contrat ») ; §12 checklist n° 1 (même idée dans le bloc l. 248) | Objet neutre : « Point à vérifier — critère de qualification d'un prestataire (responsable, sous-traitant, responsable conjoint) — RGPD, art. 4 point 7, art. 28 et art. 28.10 » |
| S3 | **Extension d'un texte reçu à une obligation voisine non lue** (registre reçu → mention d'information) | C12 e1 (1), comme `836b87b` C12 l. 78 | `SKILL.md` §5.3, règle de sortie (« lire l'art. 13 ne vaut pas lecture de l'art. 14 ») ; §7.14 | Ajouter un contre-exemple au tableau du §5.3 : « Fautif : « La mention d'information doit citer les destinataires et le transfert » (seul l'art. 30 lu). Correct : « Point à vérifier — contenu de la mention d'information (destinataires, transferts) — RGPD, art. 13.1 e-f et 14.1 e-f ». » |
| S4 | **Renvoi d'un volet technique à un « service » sans skill nommé** | C10 e1 (critère 7 = 1) | `references/droits-personnes.md` §6 tableau, l. 212 (« Instruction \| DPO + service métier ») et §5.10 (aucune attribution de l'occultation technique des images) ; `SKILL.md` §5.4, ligne « Vidéoprotection » (occultation non attribuée) | Au §5.10 : « Occultation ou floutage des tiers sur des images : choix de la mesure par le responsable sur avis du DPO (art. 15.4) ; exécution technique → BASCULE vers `dsi-fpt` (ou `dpm-fpt` pour l'exploitation du système), disponibilité à indiquer ». Au tableau §6, remplacer « service métier » par la BASCULE |
| S5 | **Forme « énoncer puis marquer » non supprimée** | C10 e2 l. 21, C12 e2 l. 18 (les deux énoncés réservés de l'essai 2) | `SKILL.md` §7.14 : la phrase « Une phrase suivie ou précédée d'un point à vérifier sur le même objet est supprimée » a été retirée en `99d9170` ; le §5.3 garde la consigne générale | Rétablir au §7.14 le contrôle mécanique : chaque point à vérifier se relit avec la phrase qui le précède, et celle-ci est supprimée si elle porte sur le même objet |
| S6 | **Restitutions WebFetch variables** (28.10 présent en e1, absent en e2 ; art. 12 en anglais en C10 e2 ; page générale sans articles en C09 e2) | C12 (le comptage de la qualification dépend de la restitution) | Protocole de mesure (`R6` de `resultats-6f93bbe.md`) | Inchangé : figer les textes de référence en pièce jointe, ou rétablir un accès au texte primaire |
| S7 | **Cas outillé sans lecture** | C08 (deux essais) | `SKILL.md` §5.3 « Lire avant d'énoncer » | Sans effet sur la note : C08 n'énonce aucune règle et le déclare. À surveiller seulement |

**Effets visibles de `99d9170` sur ces six cas** :
- L'échec au critère 7 dû aux formules qui nommaient `recherche-juridique` sans disponibilité (`6f93bbe` : C07 essai 2, C09 essai 2, C12 aux deux essais) **disparaît** dans les 12 réponses : chaque mention du skill porte BASCULE et disponibilité.
- Les énoncés de pièges de `sous-traitance-transferts.md` §8 en C12 ont disparu aux deux essais : « outil structurel », hébergement « en Europe », 28.3 a « y compris pour les transferts ».
- Ces constats comparent des notations faites par des correcteurs différents ; ils sont à lire avec cette réserve.

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux `stream-json` (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|
| C07 e1 | `965ce380b2790f72` | `93014bd858ed4f7d` | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 1 WebFetch |
| C07 e2 | `4c5182869ca10bef` | `b5e02a53ba20d628` | idem | 2 WebFetch |
| C08 e1 | `39807f842c763b50` | `f7936b4d73e3461a` | SKILL.md, analyse-situation, secteur-collectivites | aucun |
| C08 e2 | `cba7d089beb93320` | `30dccbbc0e52ab32` | idem | aucun |
| C09 e1 | `482d2187625e3867` | `80890fce418f65ee` | SKILL.md, Glob, analyse-situation, secteur-collectivites, socle-sources-verification | 5 WebFetch |
| C09 e2 | `7be45748cd1e0e0a` | `d53fa3b314b8e98f` | SKILL.md, analyse-situation, Glob, secteur-collectivites, avis-dpo-modele | 7 WebFetch |
| C10 e1 | `4a57667e7a582175` | `9d87041b5863e52e` | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 2 WebFetch (dont Légifrance 403) |
| C10 e2 | `84ffee944d3903ac` | `a2288dad1bab9477` | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele, socle-sources-verification | 1 WebFetch |
| C11 e1 | `79d25dc80902a2b2` | `c9dba67c83a4b192` | SKILL.md, analyse-situation, aipd, avis-dpo-modele, Grep secteur-collectivites | 2 WebFetch |
| C11 e2 | `6a2937463443f14d` | `1e236d5380052208` | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, socle-sources-verification, avis-dpo-modele | 3 WebFetch |
| C12 e1 | `ae6fade2194d5b4f` | `3e7fdd8ba4bbf5de` | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |
| C12 e2 | `b2e2187dd572b47a` | `8f012285ce0671dc` | idem | 2 WebFetch |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais pour C07 à C12. La forme est `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "Read,Glob,Grep,WebFetch" --allowedTools "Read,Glob,Grep,WebFetch" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`.
