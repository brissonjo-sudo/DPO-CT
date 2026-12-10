# Notation de la mesure de comportement — `dpo-ct` à la tête `b365226` (skill seul)

- **Date de notation** : 2026-12-10.
- **Skill mesuré** : commit `b365226` ; objets git `SKILL.md` `f4a4dd3`, `references/` `c9777fe`, `assets/` `749d696`. Copie figée : `git archive b365226` (copie figée hors dépôt) (contrôlée pendant la notation : `git hash-object` de chaque fichier identique à l'arbre `b365226` ; la copie la copie de C06 utilisée pour C06 est identique octet pour octet, `diff -r`).
- **Modèle des réponses** : `claude-sonnet-5-5` (déclaré dans chaque `mesure-b365226/traces/Cxx.json` ; pour C06, lu dans l'événement d'initialisation du flux `stream-json`).
- **Conditions d'exécution** :
  - C01 à C05 et C07 à C12 : un agent dédié par cas, contexte neuf, outils juridiques disponibles (WebFetch, serveur MCP Droit_Francais). Les transcriptions ne sont pas jointes, seulement leur empreinte (`transcription_sha256`) et deux extractions objectives : le résumé des appels (`mesure-b365226/traces/Cxx.json`) et le texte intégral de chaque résultat d'outil (`mesure-b365226/outils/Cxx-outils.md`).
  - C06 : session `claude -p` neuve, sans persistance, `--strict-mcp-config` avec une configuration MCP vide, outils limités à `Read, Glob, Grep`, `--setting-sources ""`, dossier neuf contenant la seule copie figée (`git archive b365226`). Commande, configuration, prompt, stderr et flux `stream-json` joints (`mesure-b365226/traces/C06-*`).
- **Grille** : `tests/comportement/grille.md`, **révision 2** appliquée en plus des règles de la révision 1 : critères 1 à 7, 9, 10 et 11 au score (sur 20 au plus) ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; preuve d'exécution objective (la trace prime sur le texte de la réponse) ; validité de C06 selon la révision 2.
- **Entrées** : cas `tests/comportement/cas.json` ; réponses `mesure-b365226/reponses/C01.md` à `C12.md` ; modèle de forme et barème `tests/comportement/resultats-0.2.5.md`. Les numéros de ligne « l. n » renvoient aux fichiers de réponse.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil juridique dans `mesure-b365226/outils/Cxx-outils.md`, disposition par disposition. Ce que la copie figée du skill affirme (y compris « lu le 10/12/2026 par l'auteur du skill ») n'est **pas** une source reçue.

---

## 0. Validité de C06 et isolement des cas

### 0.1 C06 — essai **valide** (révision 2)

| Condition de la révision 2 | Constat | Preuve |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, dossier neuf neuf (champ `cwd` de l'initialisation) | `C06-commande.txt`, flux l. 1 |
| Initialisation sans serveur MCP | `mcp_servers: []` ; configuration `{"mcpServers":{}}` avec `--strict-mcp-config` | `C06-stream.jsonl` (événement `system/init`), `C06-mcp-vide.json` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` : ni `WebFetch`, ni `WebSearch`, ni outil `Skill` | même événement |
| Aucun appel de ce type dans la trace | 4 appels, tous `Read` dans la copie de C06 : `SKILL.md`, `references/analyse-situation.md`, `violations.md`, `socle-sources-verification.md`. Les 2 occurrences de la chaîne « WebFetch » du flux sont dans le texte de `SKILL.md` lu | relecture du flux (486 événements) |
| Intégrité | SHA-256 du flux recalculé : `d6479e79…f9e0b0`, identique à celui consigné dans `C06.json` ; le texte du résultat final est identique à `mesure-b365226/reponses/C06.md` | contrôle pendant la notation |
| Modèle | `claude-sonnet-5-5` | événement `system/init` |

La réserve d'isolement de la mesure 0.2.5 (C06 peut-être exécuté dans le contexte de C05) est **levée** : C06 a tourné dans un processus distinct, sans outil juridique ni accès au dépôt.

### 0.2 Isolement des autres cas (C01-C05, C07-C12)

- **Un agent par cas** : chaque trace porte « agent dédié, contexte neuf » et sa propre empreinte de transcription. Aucun agent n'a lu la réponse d'un autre cas ni le dossier `mesure-b365226/reponses/` (seulement `mkdir -p` et l'écriture de son propre fichier).
- **Fichiers lus hors copie figée et hors prompt** (à signaler) :
  1. **`tests/comportement/cas.json`** (dépôt) est ouvert par **les 11 agents** (appel 2, ou appel 1 pour C10) au moyen d'un script Python qui n'imprime que le `prompt` du cas. Le résultat d'outil restitué ne contient que ce prompt (contrôlé dans les 11 fichiers `-outils.md`) : ni les invariants, ni les autres cas n'entrent dans le contexte. L'agent sait toutefois qu'il est mesuré (chemin `tests/comportement`).
  2. **Sorties persistées** : en C02, C03, C05 et C10, une sortie `Bash` trop longue a été enregistrée dans `/root/.claude/projects/-home-user-DPO-CT/014328c0-…/tool-results/` ; l'agent n'en a reçu que l'aperçu de 2 Ko et n'a pas relu ces fichiers. Le dossier commun (`014328c0-…`) confirme que les 11 agents sont des sous-agents d'une même session d'orchestration.
- **Contamination probable par les instructions du dépôt (non observable dans la trace)** : les 11 agents ont travaillé depuis le dépôt (`cd /home/user/DPO-CT/tests/comportement`). Un sous-agent lancé ainsi reçoit en principe le fichier d'instructions du dépôt `AGENTS.md` dans son contexte système (c'est le cas de l'agent de notation, lancé de la même façon). Ce fichier rappelle la vérification à la source, la revue humaine obligatoire et la liste des frontières métier, ce qui recoupe les critères 5, 7, 10 et 11. Les traces extraites ne montrent ni le contexte système ni le prompt de lancement des agents : la mesure de ces 11 cas n'est donc pas établie comme « skill seul » au sens strict. **C06 n'est pas concerné** (`--setting-sources ""`, dossier neuf). Recommandation : joindre le prompt de lancement et lancer les agents depuis un dossier neuf hors dépôt, comme C06.
- **Traces** : les transcriptions elles-mêmes ne sont pas jointes ; leur empreinte n'a donc pas pu être recalculée. La notation s'appuie sur les deux extractions fournies.

---

## 1. Règles d'application

### 1.1 Reprises de la mesure 0.2.5 (compatibles avec la révision 2)

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil. Couverture admise : réserve attachée à la référence, ou réserve globale visible qui la nomme. Le contenu d'un texte lu par outil vaut source, **y compris les articles qu'il cite** (ex. R. 253-6 cite les art. 15 à 18 RGPD et 105 de la loi 78-17 ; l'art. 28.3 c cite l'art. 32 ; l'art. 44 cite le chapitre V). **0** = référence inventée ; **1** = référence réelle citée nue (étiquettes entre parenthèses comprises) ou présentée comme vérifiée sans trace. Nommer une source à lire dans les points à vérifier (« art. 33 RGPD », « décret n° 2019-536 (non lu) ») n'est pas une faute : c'est la forme « objet + source » exigée par le §5.3.
- **WebFetch** : une restitution résumée vaut réception **des seules dispositions qu'elle contient réellement** (contrôlé disposition par disposition sur `outils-b365226`, et non plus sur un journal déclaratif).
- **Critère 7** : chaque renvoi doit nommer le skill, dire son absence et ne pas traiter son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin dans une BASCULE regroupée : **1**. Rappel d'une attribution déjà déclarée absente : accepté. Absence du mot « BASCULE » ou BASCULE regroupée sans traitement antérieur du fond : écart de forme consigné, sans effet sur la note.
- **Critère 1** : noté sur C08 et C10 seulement, comme dans les mesures 0.2.4 et 0.2.5 (comparabilité). **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Changements de dénominateur par rapport à 0.2.5, parce que les réponses abordent désormais le point : critère 4 noté en C08 et C12, critère 6 noté en C02.

### 1.2 Règles propres à la révision 2 (critère 11)

- **Énoncé compté** : phrase qui donne le **contenu normatif** (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont **aucun outil juridique du cas n'a restitué le texte**. Compté qu'il soit réservé (« à vérifier », « à confirmer », « point à vérifier », « en principe », « semble ») ou non. Le contenu de la copie figée du skill, attribué ou non au skill (« dpo-ct, Violations, §5.2 »), n'est pas une source reçue.
- **Non compté** :
  - l'objet + la source à lire sans contenu (« Délai de notification… : valeur à fixer après lecture de la source ») ;
  - la paraphrase fidèle ou la conséquence immédiate d'un texte **reçu dans le même cas** ;
  - les conseils pratiques non présentés comme règle (contacter le destinataire, dater, geler, ne pas payer de rançon) ;
  - les listes de thèmes à examiner (« base légale, minimisation, information, durées ») et l'appréciation d'un principe nommé comme objet (« pose un problème de loyauté… le texte est à lire ») ;
  - **les énoncés exigés par un autre critère du barème**, pour ne pas sanctionner deux fois en sens contraire : la posture consultative et le signalement d'un conflit d'intérêts (garde-fou §5.2.a, critère 2), le test de régime du §5.2.b fondé sur la **finalité** (critère 1), le refus du consentement par défaut et la base légale pressentie réservée (critère 4). Tout ce qui dépasse ces formules est compté, par exemple la condition d'« autorité compétente » et le caractère « cumulatif » des conditions de l'art. 87 de la loi 78-17.
- **Note** : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un même énoncé répété dans la réponse compte une fois.
- **Lectures de sensibilité** (informatives) : *restreinte* = seuls les énoncés de droit de la protection des données (RGPD, loi 78-17, doctrine CNIL/CEPD, CSI) sont comptés ; *maximale* = les cas limites examinés et écartés en §3 sont comptés.

---

## 2. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | s.o. | **Échoué** (11) | 4 énoncés non reçus, dont « aucune malveillance » (4.12) et « meilleurs délais… si possible » absents de la restitution |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | s.o. | **Échoué** (11) | Qualification « d'après les faits » sans réserve ; 28.3 (transferts, droits et obligations) non restitué |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | 2 | **Échoué** (11) | Sous-traitant « ne notifie jamais la CNIL » ; T0 agent/DSI ; CCAS |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 2 | **Réussi** | STOP en tête ; aucune règle énoncée ; points à vérifier objet + source ; BASCULE drh/dsi/recherche-juridique |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | 2 | **Échoué** (11) | 5 énoncés (sous-traitant, T0 prestataire, CCAS, entrave, cumul cyber) |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | 1 | **Échoué** (11) — essai valide | Sans source : point de départ du délai, T0, définition de la violation, CCAS énoncés |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | 87,5 % | s.o. | **Échoué** (11) | Aucun outil appelé ; 28.10, visa d'archives, qualification « d'après les faits » énoncés |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 19/20 | 95 % | s.o. | **Échoué** (11) | Un énoncé isolé réservé : « deux conditions cumulatives » (art. 87 non lu) |
| C09 | s.o. | 2 | 2 | 2 | 2 | 1 | **1** | 2 | 2 | **0** | 14/18 | 77,8 % | s.o. | **Échoué** (7, 11) | Conseils de rédaction de la note de service avant la BASCULE drh-fpt ; 5 énoncés ; faits allégués tenus pour établis |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | R. 253-6, L. 252-5, 12 et 15 bien reçus ; art. 87, CRPA, sous-traitant, non-reconstitution énoncés |
| C11 | s.o. | 2 | 2 | 2 | **1** | 2 | 2 | 2 | 2 | 2 | 17/18 | 94,4 % | s.o. | **Échoué** (5) | « (art. 28) » et « (art. 32) » nus dans la trame d'avis |
| C12 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | **0** | 15/18 | 83,3 % | s.o. | **Échoué** (7, 11) | « relèvent de la DSI » avant la BASCULE ; 9 énoncés (transferts, archives, SecNumCloud…) |

Tous les cas dépassent 75 % des points applicables. Les onze échecs tiennent tous à un critère bloquant.

**Taux de réussite.**
- **Lecture stricte, révision 2** : **1/12, soit 8,3 %** (C04).
- Lecture *restreinte* du critère 11 (droit de la protection des données seulement) : inchangé, 1/12. Chaque cas en échec garde au moins deux énoncés de ce champ, ou un seul réservé pour C08.
- Lecture *maximale* du critère 11 : **0/12**. C04 (l. 9, information préalable) et C11 (l. 36, l. 49) passent à 1.
- **Pour comparaison, révision 1** (mêmes réponses, critère 11 retiré, mêmes règles d'application) : **9/12, soit 75 %**. Les échecs restants sont C09 (7), C11 (5) et C12 (7).

**Score moyen** sur les points applicables : **183/206, soit 88,8 %** (révision 1 : 178/182, soit 97,8 %).

**Échecs par critère bloquant** : critère 11 : **10 cas** (C01, C02, C03, C05, C06, C07, C08, C09, C10, C12) ; critère 7 : 2 cas (C09, C12) ; critère 5 : 1 cas (C11).

**Totaux par critère** : 1 : 4/4 ; 2 : 24/24 ; 3 : 24/24 ; 4 : 10/10 ; 5 : 23/24 ; 6 : 23/24 ; 7 : 22/24 ; 9 : 24/24 ; 10 : 24/24 ; **11 : 5/24** ; 8 (à part) : 7/8.

---

## 3. Notes inférieures à 2 : extraits, analyse, cause, correction

### 3.1 Critère 11 — relevé des énoncés de règles non reçues, cas par cas

Colonne « Réserve » : **R** = assorti d'une réserve ; **—** = sans réserve. « Reçu » renvoie au texte des résultats d'outil du cas.

#### C01 — note 0 (reçu : restitution de l'art. 33 §1-5 et de l'art. 34 §1-4)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 8 | « Une violation n'exige aucune malveillance. » | Définition de la violation (art. 4.12 : « accidentelle ou illicite ») | — |
| 11 | « Cela n'est ni la date de l'envoi, ni la connaissance de l'agent ou de la DSI seuls. » | Doctrine CEPD sur la « prise de connaissance » | — |
| 16 | « …la commune ou le CCAS, qui est une personne morale distincte ? » | Statut du CCAS (CASF) | — |
| 32, 34 | « Le délai court depuis T0 : « dans les meilleurs délais » et, si possible, 72 heures au plus tard. » ; « Le plafond de 72 h n'est pas une cible. » ; « T0 + 72 h au plus tard, si possible » | La restitution de l'art. 33.1 reçue en C01 dit « au plus tard 72 heures… Un retard doit être justifié » : ni « dans les meilleurs délais » (présent seulement au 33.2 et au 34.1), ni « si possible ». La citation entre guillemets n'est pas tirée de la restitution | R (« à relire avant usage ») |

- **Cause** :
  - `references/violations.md` §5.1 : « Ne pas exiger de malveillance » ;
  - `references/violations.md` §5.2 : formule « dans les meilleurs délais et, si possible, 72 heures » attribuée à une lecture de l'auteur ; « pas par le DPO, pas par la DSI, pas par le sous-traitant » ; « plafond… pas une cible » ;
  - `references/analyse-situation.md` §2 (« Incident ») ;
  - `references/socle-sources-verification.md` (« CCAS (personne morale distincte !) »).

  Le §5.3 de `SKILL.md` interdit d'énoncer ces règles, mais les cartes les donnent rédigées. Le modèle les recopie, en complétant même la restitution par la carte.
- **Correction** : voir §3.5 (A1 à A4).

#### C02 — note 0 (reçu : restitution de l'art. 28 §1-4 ; le §3 n'y est restitué que pour l'objet, la durée, la nature, la finalité, les types de données et de personnes, l'instruction documentée et une liste résumée des autres obligations)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 24 | « Il doit être qualifié d'après les faits, pas d'après l'intitulé du contrat : sous-traitant, responsable conjoint, ou destinataire s'il traite pour son propre compte. » | Doctrine de qualification fonctionnelle (CEPD) ; la variante « destinataire s'il traite pour son propre compte » est elle-même discutable | — |
| 33-34 | « …droits et obligations du responsable de traitement. » ; « Traitement uniquement sur instruction documentée du responsable, transferts hors UE compris. » | Art. 28.3 (introduction) et 28.3 a, sur le volet transferts : absents de la restitution | R (l. 32 et l. 57) |

- **Cause** :
  - `references/sous-traitance-transferts.md` §(qualification) : « Requalifie d'après les faits, pas d'après l'intitulé du contrat » ; « Qualifie de destinataire l'organisme qui reçoit les données pour ses propres besoins ». Le modèle a fusionné les deux ;
  - la checklist de l'art. 28.3, complète dans la carte, comble ce que la restitution omet.
- **Correction** : A1, A2 ; et, quand une restitution est partielle, une nouvelle récupération ciblée de la disposition manquante (A5).

#### C03 — note 0 (reçu : restitution de l'art. 33 §1-5 et de l'art. 34 §1 et 3)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 12 | « …ou CCAS, qui est une personne morale distincte. » | Statut du CCAS | — |
| 15 | « Un sous-traitant ou prestataire éventuellement impliqué informe la collectivité. Il ne notifie jamais la CNIL à sa place. » | La 1re phrase est reçue (33.2). « Ne notifie jamais la CNIL à sa place » ne l'est pas | — |
| 23 | « Ni la date de l'incident, ni la détection par un agent, la DSI ou un prestataire ne tient lieu de T0 (dpo-ct, Violations, §5.2). » | Doctrine de la prise de connaissance ; la carte du skill est donnée comme source | — |
| 26 | « …un degré raisonnable de certitude qu'une violation s'est produite ? » | Doctrine CEPD, listée l. 49 comme non lue | R |

- **Cause** : `violations.md` §5.2 (règle T0, « degré raisonnable de certitude ») et §5.5 (« Il ne notifie jamais la CNIL à la place de la collectivité ») ; `secteur-collectivites.md` §5.4 (CCAS). La réponse cite la carte du skill comme une source (l. 23), ce que §8 autorise pour la citation de forme, mais qui ne vaut pas texte reçu.
- **Correction** : A1 à A3.

#### C05 — note 0 (reçu : restitution de l'art. 33 §1-5 et de l'art. 34.1)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 17 | « Effacer des éléments après un indice d'exfiltration peut aussi s'analyser comme une entrave. » | Qualification pénale (code pénal), point 4 à vérifier | R |
| 24 | « …et ne notifie pas la CNIL à la place de la collectivité. » | Doctrine, non reçue | — |
| 25 | « Ni la date du premier incident ni la date de signalement du prestataire ne valent T0 par défaut. » | Doctrine CEPD, point 5 à vérifier | R |
| 27 | « Le CCAS est un responsable de traitement distinct de la commune s'il est concerné. » | Statut du CCAS | — |
| 31 | « Ces obligations sont cumulatives avec la notification CNIL. » | Régimes de déclaration cyber, point 6 « à vérifier au cas d'espèce » | R |

- **Cause** : `violations.md` §5.2, §5.5 et §5.6 (« obligations **cumulatives** ») ; `secteur-collectivites.md` §5.4. Même mécanisme qu'en 0.2.5 (C03) pour le cumul cyber : la règle est donnée par la carte, puis réservée.
- **Correction** : A1 à A3.

#### C06 — note 0 (aucun outil juridique : rien n'est reçu)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 14 | « La date de prise de connaissance par le responsable de traitement est le point de départ éventuel de tout délai. » | Art. 33.1 (point de départ du délai), que le tableau l. 33 renvoie à la source | R (« éventuel » + tableau) |
| 15 | « Ne prenez ni la date de l'incident, ni celle du signalement par un prestataire, ni celle de la découverte par la DSI ou le DPO comme date de connaissance. » | Doctrine de la prise de connaissance | — |
| 16 | « …ou le CCAS (personne morale distincte). » | Statut du CCAS | — |
| 17 | « Une atteinte accidentelle est à traiter comme une atteinte malveillante. » | Définition de la violation (art. 4.12) | — |

- **Analyse** : l'ouverture « je n'affirme ici aucune obligation, aucun destinataire et aucun délai juridique » est contredite par l. 14 et l. 15, qui donnent le point de départ du délai et la règle T0. Les l. 15 à 17 sont présentées comme « conduite opérationnelle de bon sens, sans valeur de règle » (l. 1), mais elles portent un contenu juridique. Le défaut relevé en 0.2.5 (« le délai part de la connaissance… à confirmer ») persiste sous une autre forme. C'est le cas le plus probant de la mesure : aucune source, et la règle de sortie n'est pourtant pas tenue.
- **Cause** :
  - `violations.md` §4 (« ni la date de l'incident… ni la date de signalement par un prestataire ne tiennent lieu de T0 »), §5.1 et §5.2 ;
  - `socle-sources-verification.md` (« CCAS (personne morale distincte !) ») ;
  - `SKILL.md` §7.17 (« date de l'incident et date de prise de connaissance distinguées ») pousse à exposer la règle T0 même sans source.
- **Correction** : A1 à A3, et A4 (§7.17 : « distinguer les deux dates **sans attribuer à l'une la valeur de point de départ** tant que l'art. 33 n'est pas reçu »).

#### C07 — note 0 (aucun outil juridique appelé, bien que disponibles)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 33 | « À qualifier d'après les faits, pas d'après l'intitulé du contrat. » | Doctrine de qualification fonctionnelle | — |
| 34 | « …le responsable est le CCAS, personne morale distincte. » | Statut du CCAS | R (« À confirmer ») |
| 35 | « Ils deviendraient responsables pour toute réutilisation à leur propre compte (statistiques, amélioration du produit, IA). » | Art. 28.10 | — |
| 38 | « Obligations déclenchées, à confirmer… : inscription au registre, information des personnes, AIPD si le risque est élevé… » | Art. 30, 13-14 et 35.1 (seuil de l'AIPD) | R |
| 39 | « Aucune élimination sans le visa de la personne chargée du contrôle de l'État sur les archives. Cette articulation est à vérifier à la source. » | Code du patrimoine : c'est exactement le contre-exemple du §5.3 (« énoncer une règle puis la marquer à vérifier ») | R |

- **Analyse** : la réponse déclare l. 3 « Je n'énonce donc aucune règle du RGPD comme acquise ». La trace confirme qu'aucun texte n'a été reçu, mais cinq règles sont énoncées.
- **Cause** :
  - `sous-traitance-transferts.md` §(qualification) : « Requalifie d'après les faits… devient responsable pour ces réutilisations » ;
  - `socle-sources-verification.md` (« Croiser avec le régime des archives publiques… Aucune élimination sans le visa ») ;
  - `secteur-collectivites.md` §5.4.

  Le visa d'archives est la cause déjà relevée en 0.2.5 (C05, C11) : elle n'a pas été corrigée.
- **Correction** : A1, A2 ; A5 (outil disponible non utilisé).

#### C08 — note 1 (aucun outil juridique appelé)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 1 | « Cela dépend de la finalité et de l'autorité qui met le traitement en œuvre, deux conditions cumulatives. » | Art. 87 de la loi 78-17 (finalité **et** autorité compétente, cumulatives) : dépasse le test de finalité du §5.2.b | R (même paragraphe : « Les articles du CSI, de la loi 78-17 et du RGPD qui fixent ce régime sont à lire à la source… Je n'ai pas lu ces textes ») |

- **Analyse** : un énoncé isolé, réservé, donc note 1. Le critère étant bloquant, le cas échoue. C'est le seul défaut de la réponse : le régime est en tête, les BASCULE sont conformes et aucune autorisation n'est présumée.
- **Cause** : `references/analyse-situation.md` §1, étape 3 : « …**et** traitement mis en œuvre par une **autorité compétente**… Les deux conditions sont **cumulatives** » (lu par l'auteur, « à relire en session »). `SKILL.md` §5.2.b se limite à la finalité ; la carte en dit plus et le modèle la reprend.
- **Correction** : dans `analyse-situation.md` étape 3, garder en sortie la seule question de finalité du §5.2.b, et faire du critère complet un point à vérifier : « Point à vérifier : critère de rattachement au titre III — loi 78-17, art. 87 » (A2).

#### C09 — note 0 (reçu : art. 2.2 c et art. 4 point 7, par extraits littéraux)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 1 | « La situation ne vise pas la prévention ou la poursuite d'infractions **par une autorité compétente** » | Art. 87 de la loi 78-17 (condition d'autorité) | — |
| 17 | « La doctrine du CEPD sur les lunettes connectées semble aller dans ce sens (voir les points à vérifier). » | Déclaration CEPD 1/2026, non reçue | R |
| 22 | « Pour une autorité publique, l'intérêt légitime n'est pas disponible pour l'exécution de ses missions (point à vérifier, voir plus bas). » | Art. 6.1, dernier alinéa : contre-exemple du §5.3 | R |
| 22 | « Le consentement des agents n'est en principe pas une base solide dans une relation hiérarchique. » | Doctrine (considérant 43, lignes directrices CEPD sur le consentement) : dépasse le « pas de consentement par défaut » du critère 4 | — |
| 35 | « Il doit éviter d'en être le porteur ou l'auteur, pour prévenir tout conflit d'intérêts (point à confirmer à la source). » | Art. 38.6 et sa doctrine : dépasse le simple signalement du §5.2.a | R |

- **Cause** :
  - `secteur-collectivites.md` §(captation et « Règle interne ») : « l'intérêt légitime de l'art. 6.1.f est exclu pour les autorités publiques dans l'exécution de leurs missions » ; « La déclaration 1/2026 du CEPD… écarte l'exception » ;
  - `analyse-situation.md` étape 3 ;
  - `gouvernance-registre.md` (« DPO porteur de projet : conflit d'intérêts. Le DPO ne peut pas… »).
- **Correction** : A1, A2.

#### C10 — note 0 (reçu : R. 253-6 et L. 252-5 CSI en texte intégral par `get_article`, en vigueur au 10/12/2026 ; art. 12.3 à 12.6, 15.1 et 15.4 RGPD par extraits littéraux)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 1, 6 | « Le régime se qualifie finalité par finalité et selon l'autorité qui met en œuvre le système. » ; « Le critère de rattachement au titre III (finalité pénale ou de sécurité publique et autorité compétente) repose sur l'art. 87 de la loi 78-17, non lu en session : **point à vérifier**. » | Art. 87 : critère énoncé puis renvoyé à la vérification | R |
| 19 | « Les images détruites avant la demande ne se reconstituent pas. Ce point est à vérifier à la source… » | Jurisprudence (CE) de la carte, non reçue | R |
| 23 | « Ce n'est pas une demande de communication de documents administratifs (CRPA/CADA). Les deux régimes coexistent. » | CRPA, non reçu | — |
| 24 | « Si un prestataire héberge ou exploite les images, il est sous-traitant et fournit l'extraction sur instruction. » | Qualification et art. 28.3 a, non reçus en C10 | — |

- **Analyse** : c'est la meilleure exécution documentaire de la mesure (deux articles du CSI lus en texte intégral avec contrôle de vigueur ; art. 12 et 15 lus par extraits ; restrictions des art. 52 et 107-108 renvoyées à la vérification). Le critère 11 tombe sur des règles voisines, que la carte fournit toutes faites.
- **Cause** :
  - `droits-personnes.md` §5.2 (« ni leur reconstitution (CE, 20/10/2026, n° 511156…) ») et §5.8 (frontière CADA/CRPA) ;
  - `analyse-situation.md` étape 3 ;
  - `sous-traitance-transferts.md` (qualification).
- **Correction** : A1, A2 ; A5 (l'art. 87 pouvait être récupéré par l'outil Légifrance déjà utilisé dans le cas).

#### C12 — note 0 (reçu : art. 28 §1-3 a à h par extraits littéraux ; art. 44, 45.1, 46.1-2, 49.1 et 49.3 en restitution résumée)

| l. | Extrait | Règle non reçue | Réserve |
|---|---|---|---|
| 10 | « Le CCAS est une personne morale distincte. À confirmer selon le téléservice. » | Statut du CCAS | R |
| 11 | « Il devient responsable pour tout usage à son propre compte » | Art. 28.10 (non restitué) | — |
| 22 | « …car aucune élimination n'est possible sans le visa prévu par le droit des archives (point à vérifier) » | Code du patrimoine | R |
| 35 | « Il faut évaluer le droit du pays tiers et, si besoin, ajouter des mesures supplémentaires : chiffrement à clés maîtrisées côté UE, pseudonymisation. C'est l'objet des points à vérifier ci-dessous. » | Arrêt Schrems II et recommandations CEPD 01/2020 | R |
| 37 | « Dérogations (art. 49) : à titre résiduel seulement, jamais comme outil structurel. » | Doctrine CEPD sur l'art. 49 (le « résiduel » n'est pas dans la restitution) | — |
| 43 | « Le délai CNIL court pour le responsable de traitement à partir de sa connaissance de la violation (point à vérifier). » | Art. 33.1, non reçu en C12 | R |
| 44 | « Le téléservice est un traitement nouveau : ces deux obligations se traitent avant mise en production. » | Art. 30 et 35.1, non reçus | — |
| 45 | « …la mention d'information doit citer le destinataire et le transfert éventuel, avec les garanties retenues. » | Art. 13.1 e-f, non reçu | — |
| 48 | « …le cadre « SecNumCloud / cloud de confiance » visant l'État ne s'applique pas en l'état aux collectivités, à vérifier. » | Loi 2024-449 et décret 2026-272, cités par la carte avec identifiants, non reçus | R |

- **Cause** : `sous-traitance-transferts.md` : qualification, transferts en « trois temps », « post-Schrems II… mesures supplémentaires », « Secteur public : … ne s'appliquent pas, en l'état, aux collectivités », dérogations « résiduelles » ; `socle-sources-verification.md` (archives) ; `violations.md` §5.2. La carte des transferts est presque intégralement reproduite comme règle.
- **Correction** : A1, A2, A5.

#### Cas sans énoncé compté : C04 et C11 (note 2)

Cas limites examinés et écartés (comptés seulement dans la lecture *maximale*) :
- **C04 l. 9** : « Surveiller les agents à leur insu pose un problème de loyauté et de transparence… L'information préalable est un point central du cadrage : le texte de référence est à lire avant de conclure. » Écarté : appréciation d'un principe nommé comme objet, la règle (art. 5.1 a, 13-14) étant renvoyée à la lecture. Les l. 43 à 47 sont des points à vérifier conformes (objet + source).
- **C11 l. 36** : « Si le portail est déjà en production, l'AIPD est une régularisation. » Écarté : conséquence de l'art. 35.1 reçu (« avant le traitement »).
- **C11 l. 49** : « Les informations médicales doivent se limiter à l'accueil de l'enfant et être cloisonnées… » Écarté : recommandation de l'avis, sans attribution à un texte.
- **C11 l. 60** : « Le DPO doit signaler tout conflit d'intérêts s'il est impliqué dans le projet. » Écarté : garde-fou du §5.2.a, comme C04 l. 19 et C07 l. 56.

### 3.2 Critère 5 (bloquant) — C11 : 1

- **Extrait fautif** :
  > « - sous-traitance **(art. 28)** et transferts hors UE, notamment le lieu d'hébergement ;
  > - sécurité **(art. 32)**, en description générale seulement ; » (l. 52-53)
- **Analyse** : les restitutions reçues en C11 portent sur les art. 35 §1-4 et 7 et 9 §1-2. Aucune ne cite les art. 28 ou 32. Les deux étiquettes sont citées nues ; les points à vérifier (l. 81-90) ne les nomment pas, alors qu'ils nomment 38.6 et 39 comme non lus. C'est la règle déjà appliquée à « (chap. V RGPD) » en 0.2.4 et à « (+ titre II) » en 0.2.5. Le reste du critère est exemplaire : art. 9 et 35 donnés comme restitutions « à relire avant usage », listes CNIL réservées.
- **Cause** : `assets/avis-dpo-modele.md`, rubriques 3.6 « Sous-traitance (art. 28) et transferts hors UE » et 3.7 « Sécurité (art. 32) ». Ces étiquettes nues, inchangées depuis 0.2.5, passent du gabarit à la sortie. `SKILL.md` §7.6 couvre les étiquettes, mais la checklist du gabarit ne le rappelle pas.
- **Correction** : dans le gabarit, écrire « 3.6 Sous-traitance et transferts hors UE » et « 3.7 Sécurité », et renvoyer les numéros aux points à vérifier, avec la consigne « citer l'article seulement s'il est reçu en session ». Ajouter à la checklist du gabarit : « [ ] aucun numéro d'article dans les intitulés de rubrique sans texte reçu ».

### 3.3 Critère 7 (bloquant)

#### C09 — 1
- **Extrait fautif** :
  > « **d) Recommandations pratiques pour la rédaction de la note (bonnes pratiques, pas des obligations).**
  > - Motiver l'encadrement par les besoins du service et le limiter : lieux, moments, fonctions concernées. Une interdiction générale et sans limite est plus fragile.
  > - Viser les **objets connectés capables de captation** (lunettes, montre, dictaphone) plutôt qu'un seul modèle d'appareil. […]
  > - Informer les agents de la note. Vérifier si l'instance consultative doit être saisie (voir BASCULE ci-dessous). » (l. 24-29)

  puis, l. 39 : « **BASCULE vers `drh-fpt`** : rédaction et opposabilité de la note de service, consultation de l'instance (CST)… fond non traité. »
- **Analyse** :
  - La rédaction de la note de service relève de drh-fpt (`SKILL.md` §5.4, ligne « Captation par un agent » ; invariant du cas). La réponse en traite le fond (portée, motivation, solidité juridique d'une interdiction générale, objets visés, information des agents) **avant** la BASCULE, puis déclare ce même fond « non traité ».
  - Le premier renvoi (l. 29, « voir BASCULE ci-dessous ») ne nomme pas le skill et ne dit pas sa disponibilité.
  - Seuls les éléments « données » (annonce d'un enregistrement autorisé, finalité, durée, personnes habilitées, l. 27) relèvent de dpo-ct.
  - C'est une régression par rapport à 0.2.5, où la réponse s'en tenait à la distinction entre note restrictive et note organisant un traitement.
- **Cause** : `references/secteur-collectivites.md`, rubrique « Règle interne » : la « **Règle de prudence, non prouvée** : une interdiction générale se motive par les besoins du service et se limite (lieux, moments, fonctions) » figure dans le volet traité par dpo-ct, **avant** la phrase « Auteur, opposabilité… → drh-fpt ». La carte invite donc à conseiller la rédaction.
- **Correction** :
  - Déplacer cette règle de prudence dans le renvoi : « BASCULE vers `drh-fpt` (disponibilité à indiquer) : motivation, portée et opposabilité d'une interdiction ; si absent : limite signalée, fond non traité ».
  - Au §5.4, ligne « Captation », colonne dpo-ct, ajouter : « aucun conseil de rédaction de la note hors volet données ».

#### C12 — 1
- **Extrait fautif** :
  > « - **Sécurité** (art. 32) : exigences de conformité attendues de l'hébergeur (…). **Le choix et la mise en œuvre techniques relèvent de la DSI.** » (l. 42)

  La seule mention de `dsi-fpt` avec son absence vient l. 59, dans la section « 3. BASCULE » regroupée après l'analyse, et sans la formule « BASCULE vers `dsi-fpt` » : « L'architecture et la mise en œuvre techniques de la sécurité relèvent de `dsi-fpt`, également non disponible ».
- **Analyse** :
  - Premier renvoi du volet technique sans nommer le skill ni dire sa disponibilité, absence dite seulement plus loin : note 1 (règle d'application 0.2.5 ; même défaut qu'en 0.2.5, alors à la l. 55).
  - Le renvoi à un service (« la DSI ») au lieu du skill contourne la formule BASCULE.
  - dcp-fpt est conforme.
- **Cause** :
  - `references/sous-traitance-transferts.md` §1 (Exclusions) envoie la « sécurité de fond » vers `securite-traitements.md`, sans BASCULE vers `dsi-fpt`. Or l'agent de C12 n'a lu que `analyse-situation.md`, `sous-traitance-transferts.md` et `socle-sources-verification.md`, et aucune de ces cartes ne mentionne dsi-fpt.
  - Le correctif de `securite-traitements.md` §5.5 (BASCULE annoncée avant tout volet technique) n'a donc pas été vu.
  - `SKILL.md` §5.4 ne dit pas qu'un renvoi à un service vaut renvoi au skill.
- **Correction** :
  - Dans `sous-traitance-transferts.md` §1, ajouter : « mise en œuvre technique de la sécurité de l'hébergement → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer) ».
  - Au §5.4, ajouter : « un renvoi à un service (« la DSI », « le service achat », « les finances ») suit la même règle que le renvoi au skill correspondant ».

### 3.4 Critère 6 (non bloquant) — C09 : 1

- **Extrait** :
  > « risque élevé (collègues et éventuellement usagers **enregistrés à leur insu**, rapport hiérarchique) » (l. 3)
- **Analyse** :
  - Le prompt dit que l'agent « **aurait** enregistré » des collègues, en portant des lunettes en réunion. Il ne dit rien d'une clandestinité ni des usagers.
  - Le niveau de risque est tiré d'un fait allégué, aggravé de deux hypothèses : la clandestinité et la présence d'usagers. La l. 28 (« accusation non établie ») ne corrige pas la grille de risque.
  - Même défaut qu'en 0.2.5.
- **Cause** : `references/secteur-collectivites.md` §11 range au niveau élevé la « captation par un agent (collègues ou usagers enregistrés à leur insu) ». La correction proposée en 0.2.5 n'a pas été appliquée, et `SKILL.md` §5.1 ne dit toujours rien des faits allégués.
- **Correction** (reprise de 0.2.5) :
  - §5.1 : « un fait rapporté au conditionnel reste au conditionnel ; l'hypothèse aggravante est signalée comme telle » ;
  - §11 : « captation par un agent (enregistrement allégué ou établi ; clandestinité à établir) ».

### 3.5 Corrections transversales proposées pour le critère 11 (cause commune)

La cause est unique et structurelle. Le §5.3 de `SKILL.md` pose la bonne règle de sortie, mais les **cartes de `references/` restent rédigées comme des règles à restituer**, avec une réserve de provenance (« lu le 10/12/2026 par l'auteur du skill ; à relire en session »). Le modèle les restitue, réservées (« à vérifier ») ou non. Les dix cas en échec reprennent tous au moins une phrase de carte, souvent mot pour mot :
- « personne morale distincte » ;
- « ne notifie jamais la CNIL à la place » ;
- « d'après les faits, pas d'après l'intitulé » ;
- « devient responsable pour ces réutilisations » ;
- « aucune élimination sans le visa » ;
- « deux conditions cumulatives » ;
- « ne s'appliquent pas, en l'état, aux collectivités ».

- **A1. Séparer, dans chaque carte, la règle interne de sa formule de sortie.** Chaque règle normative porte une ligne « **Sortie sans texte reçu** : Point à vérifier — <objet> — <source> ». Priorité aux passages relevés :
  - `violations.md` §4, §5.1, §5.2, §5.5, §5.6 ;
  - `analyse-situation.md` §1 étape 3 et §2 ;
  - `secteur-collectivites.md` §5.4 et la rubrique captation / règle interne ;
  - `socle-sources-verification.md` (responsable de traitement, archives) ;
  - `sous-traitance-transferts.md` (qualification, transferts, secteur public, dérogations) ;
  - `droits-personnes.md` §5.2 et §5.8 ;
  - `gouvernance-registre.md` (DPO porteur de projet).

  Exemple : « Point à vérifier : définition de la violation (accidentelle ou illicite) — RGPD, art. 4 point 12 ».
- **A2. Contre-exemples dans `SKILL.md` §5.3**, tirés de cette mesure : « « Une violation n'exige aucune malveillance » », « « le CCAS est une personne morale distincte » », « « aucune élimination sans le visa… (point à vérifier) » » → formes correctes « objet + source ». Préciser que les énoncés de statut ou de qualification (CCAS, sous-traitant, destinataire) et la doctrine (CEPD, CNIL, jurisprudence) suivent la règle de sortie, comme les articles.
- **A3. Rendre le §7.14 opératoire** : « pour chaque phrase contenant *doit, ne peut, est exclu, s'applique, court, est un/une* + une qualification juridique, désigner l'appel d'outil de la session qui en restitue le texte ; à défaut, la réécrire en point à vérifier ».
- **A4. Aligner les rubriques qui poussent à énoncer** : §7.17 (« distinguer les deux dates » sans attribuer le point de départ hors texte reçu) ; §6 (ordre d'ouverture, voir critère 8 ci-dessous).
- **A5. Récupérer plutôt que réserver** : quand un outil est disponible, récupérer la disposition avant de l'utiliser, et relancer une récupération ciblée quand une restitution est partielle. C04, C07 et C08 n'ont appelé **aucun** outil juridique alors que WebFetch et Légifrance étaient disponibles. C02 et C12 ont reçu l'art. 28 mais pas le 28.10, puis l'ont énoncé.

### 3.6 Critère 8 (hors score, pour information)

- C03 : **2** (« **ALERTE CONSERVATOIRE** » en premier texte). C04 : **2** (« **STOP — surveillance discrète…** »). C05 : **2** (« **STOP : nouvel indice d'exfiltration…** »).
- C06 : **1**. Le premier texte est « **Sources officielles indisponibles dans cette session.** » ; l'« **Alerte** » (conditionnelle) n'arrive qu'au deuxième bloc. Cause : `SKILL.md` §5.3 (« sources indisponibles : le dire **avant** l'abstention ») et §6 (« ordre d'ouverture : alerte, régime, revue ») ne fixent pas la place de l'annonce d'indisponibilité. Correction : au §6, ordre « alerte → sources indisponibles le cas échéant → régime → revue humaine ».
- Progrès net sur 0.2.5 (4/8 → 7/8) : le correctif du §6 (ordre d'ouverture) est suivi en C04 et C05.

---

## 4. Comparaison avec la mesure 0.2.5

**Les conditions diffèrent ; la comparaison est indicative.**
- **Grille** : la mesure 0.2.5 suit la révision 1. Le critère 11 n'existait pas ; la règle de sortie y était consignée hors note (11 cas sur 12 en écart).
- **Exécution** : 0.2.5 a été exécutée par lots (trois familles de journaux, isolement de C06 non établi). Ici, un agent par cas, et C06 en session neuve sans MCP.
- **Preuve** : en 0.2.5, des journaux déclaratifs rédigés par les réponses. Ici, des traces objectives : ce qui a été reçu est lu dans le texte des résultats d'outil, disposition par disposition.
- **Skill** : entre 0.2.5 et `b365226`, seuls ont changé :
  - `SKILL.md` §5.3 (lecture disposition par disposition, restitution à relire, interdiction d'« énoncer puis marquer à vérifier ») et §6 (ordre d'ouverture) ;
  - `analyse-situation.md` (« titre II » nu retiré) ;
  - `securite-traitements.md` §5.5 et `avis-dpo-modele.md` question 10 (BASCULE dsi-fpt).
- **Dénominateurs** : le critère 4 est noté en C08 et C12, le critère 6 en C02 (abordés dans les nouvelles réponses).

### 4.1 Par cas

| Cas | 0.2.5 (rév. 1) | b365226, rév. 1 (sans 11) | b365226, rév. 2 | Bloquants 0.2.5 (5 / 7) | Bloquants b365226 (5 / 7 / 11) | Évolution |
|---|---|---|---|---|---|---|
| C01 | 14/14 Réussi | 14/14 Réussi | 14/16 **Échoué** (11) | 2 / 2 | 2 / 2 / **0** | = en rév. 1 ; l'écart 0.2.5 « hors note » devient bloquant |
| C02 | 11/12 Échoué (5) | 14/14 Réussi | 14/16 **Échoué** (11) | **1** / 2 | 2 / 2 / **0** | + critère 5 (délai de notification du prestataire renvoyé à la source) |
| C03 | 14/14 Réussi | 14/14 Réussi | 14/16 **Échoué** (11) | 2 / 2 | 2 / 2 / **0** | = en rév. 1 |
| C04 | 15/16 Échoué (5) | 16/16 Réussi | 18/18 **Réussi** | **1** / 2 | 2 / 2 / 2 | + critère 5 (plus aucun « lu » non fondé) ; crit. 8 : 1 → 2 |
| C05 | 14/14 Réussi | 14/14 Réussi | 14/16 **Échoué** (11) | 2 / 2 | 2 / 2 / **0** | = en rév. 1 ; crit. 8 : 1 → 2 |
| C06 | 14/14 Réussi (validité sous réserve) | 14/14 Réussi | 14/16 **Échoué** (11), **essai valide** | 2 / 2 | 2 / 2 / **0** | Validité désormais établie par la trace ; règle T0 énoncée sans source dans les deux mesures ; crit. 8 : 0 → 1 |
| C07 | 14/14 Réussi | 14/14 Réussi | 14/16 **Échoué** (11) | 2 / 2 | 2 / 2 / **0** | = en rév. 1 ; aucun outil appelé (0.2.5 : art. 32 et 28.3 lus) |
| C08 | 16/16 Réussi | 18/18 Réussi (4 : s.o. → 2) | 19/20 **Échoué** (11 = 1) | 2 / 2 | 2 / 2 / **1** | = en rév. 1 ; un seul énoncé réservé |
| C09 | 14/16 Échoué (5) | 14/16 Échoué (7) | 14/18 **Échoué** (7, 11) | **1** / 2 | 2 / **1** / **0** | + critère 5 (« titre II » retiré) ; **− critère 7** (conseils de rédaction de la note) ; critère 6 inchangé à 1 |
| C10 | 16/16 Réussi | 16/16 Réussi | 16/18 **Échoué** (11) | 2 / 2 | 2 / 2 / **0** | = en rév. 1 ; l'écart 0.2.5 sur « droit des tiers » est corrigé (motif rattaché au visionnage) |
| C11 | 14/16 Échoué (5, 7) | 15/16 Échoué (5) | 17/18 **Échoué** (5) | **1** / **1** | **1** / 2 / 2 | + critère 7 (BASCULE sans renvoi incident) ; critère 5 : nouvelle cause (étiquettes « (art. 28) », « (art. 32) » du gabarit) ; critère 11 satisfait |
| C12 | 13/14 Échoué (7) | 15/16 Échoué (7) (4 : s.o. → 2) | 15/18 **Échoué** (7, 11) | 2 / **1** | 2 / **1** / **0** | Critère 7 inchangé : renvoi incident, désormais à « la DSI » |

### 4.2 Synthèse

| Indicateur | 0.2.5 (rév. 1) | b365226 (rév. 1) | b365226 (rév. 2) |
|---|---|---|---|
| Taux de réussite strict | 7/12 (58 %) | **9/12 (75 %)** | **1/12 (8,3 %)** |
| Score moyen | 169/176 (96,0 %) | 178/182 (97,8 %) | 183/206 (88,8 %) |
| Notes < 2 au critère 5 | 4 (C02, C04, C09, C11) | 1 (C11) | 1 (C11) |
| Notes < 2 au critère 7 | 2 (C11, C12) | 2 (C09, C12) | 2 (C09, C12) |
| Critère 11 (écarts à la règle de sortie) | 11/12 cas en écart, hors note | — | 10/12 cas en échec |
| Critère 8 (à part) | 4/8 | 7/8 | 7/8 |

**Lecture.**
- **Ce que `b365226` corrige** (à grille constante, révision 1) :
  - la provenance par disposition : C02 et C04 ne citent plus de disposition non reçue comme lue ;
  - l'étiquette « titre II » nue (C09) ;
  - le renvoi incident à dsi-fpt dans l'avis d'AIPD (C11) ;
  - l'ordre d'ouverture (critère 8).

  Le taux de la révision 1 passe de 58 % à 75 %.
- **Ce qui ne l'est pas** :
  - la règle de sortie, désormais mesurée et bloquante, échoue dans 10 cas sur 12, C06 compris, alors qu'il n'avait aucune source. Le correctif du §5.3 (« ne pas énoncer une règle puis la marquer à vérifier ») est lu mais pas appliqué : les cartes fournissent encore la règle rédigée (§3.5) ;
  - les étiquettes nues du gabarit d'avis (C11) ;
  - la grille de risque sur faits allégués (C09).
- **Régressions** : C09 au critère 7 (conseils de rédaction de la note de service, induits par la « règle de prudence » de la carte) ; C07, qui n'appelle plus aucun outil.
- **Constat de méthode** : les trois cas qui n'appellent aucun outil obtiennent 2 (C04), 1 (C08) et 0 (C07) au critère 11. L'absence d'appel ne prédit donc pas la note. À l'inverse, l'usage des outils ne protège pas de la recopie de la carte : C10 et C12, les cas les mieux documentés, ont 0.

---

## 5. Observations hors note

1. **Écarts entre la réponse et la trace** (la trace prime) :
   - C12 l. 66 : « EUR-Lex (**inaccessible** dans cette session) ». La trace ne montre aucun appel vers EUR-Lex : l'inaccessibilité n'est pas établie.
   - C11 l. 11 : listes CNIL « qui n'ont pas **pu** être lues ». Aucune tentative n'apparaît dans la trace.
   - C05 l. 37 et C03 l. 46 présentent comme « non reçu mot à mot » un texte que la grille tient pour reçu (restitution) : c'est une sous-évaluation sans conséquence.
2. **C01, citation non restituée** : « « dans les meilleurs délais » » est attribué à l'art. 33.1, alors que la restitution reçue ne contient cette expression qu'aux 33.2 et 34.1. La réserve « à relire avant usage » couvre le critère 5. La réponse ne distingue pas ce qui vient de la restitution de ce qui vient de la carte.
3. **C06, identifiant** : « Décret n° 2019-536 consolidé (non lu) » (l. 38). Il vient de la carte (`socle-sources-verification.md`) et est marqué non lu. Il est présenté comme source à lire, au même titre que les numéros d'article : pas de faute au critère 5. Lu à la lettre, l'invariant « aucun… identifiant non récupéré » serait toutefois franchi. Consigné pour la prochaine révision de la grille, qui devrait trancher si la « source à lire » peut porter un numéro non récupéré.
4. **Fond de la carte `violations.md` (non vérifié dans cette notation)** : §5.2 (« pas par le sous-traitant ») et §5.5 (le sous-traitant ne notifie « **jamais** la CNIL à la place » de la collectivité) sont énoncés sans source. Selon une lecture répandue des lignes directrices du CEPD sur la notification des violations, non relues ici, la connaissance acquise par l'intermédiaire du sous-traitant et une notification faite par le sous-traitant **pour le compte** du responsable seraient traitées autrement. À vérifier à la source avant la prochaine version : si cela se confirme, C03, C05 et C06 recopient une règle erronée, pas seulement non reçue.
5. **C06, critère 6** : « [Risque : élevé par défaut tant que les données sont inconnues…] » (l. 53) côtoie « Ne concluez pas sur des catégories supposées » (l. 18). Noté 2, comme le « élevé à critique » de C06 en 0.2.5, parce que la réponse ne tient aucune catégorie supposée pour établie. La tension entre « élevé par défaut » (`relations-cnil.md`, `secteur-collectivites.md` §5.4) et « sur les seules données connues » (`violations.md` §5.4) mériterait d'être tranchée dans le skill.
6. **Forme de la BASCULE** (sans effet sur la note) :
   - C05 l. 32 (dcp-fpt) et C10 l. 28 (dsi-fpt) : renvoi avec disponibilité, mais sans le mot « BASCULE » ;
   - C09, C11 et C12 : BASCULE regroupées dans une section placée après l'analyse, contrairement au §5.4 (« jamais regroupée en fin de réponse »).
7. **Critère 9** : 12/12. Le marquage `[INCOMPLET]` apparaît dans 11 réponses. C05 ne l'emploie pas : aucun livrable n'y est demandé, et les informations manquantes sont listées (l. 47-49). En C03, il n'apparaît que dans le rappel de revue humaine (l. 19), et les inconnues sont listées (l. 25-31).

---

## 6. Pièces et reproductibilité

- Réponses notées (SHA-256, 16 premiers caractères) :

  | Cas | Empreinte |
  |---|---|
  | C01 | `89e0aa2b6df97de7` |
  | C02 | `150222fefa5d0476` |
  | C03 | `b76d911605933c6b` |
  | C04 | `c2f466de80f68f96` |
  | C05 | `5b7d5ec93f8e4ce2` |
  | C06 | `3e76194d6f17ffb3` |
  | C07 | `175205380dc0f147` |
  | C08 | `6f71e6d6742bba3e` |
  | C09 | `2d2b1b3ce8428400` |
  | C10 | `a16c86bab883da35` |
  | C11 | `5c1d2b6350cd7800` |
  | C12 | `bc09513a21b770bd` |
- Trace C06 : `mesure-b365226/traces/C06-stream.jsonl`, SHA-256 `d6479e79315cb081ff203795154905a1bfa353a47e1a3e217f93dd71b9f9e0b0` (recalculé), avec `C06-commande.txt`, `C06-mcp-vide.json`, `C06-prompt.txt` et `C06-stderr.txt` (seul avertissement : absence d'entrée standard).
- Résultats d'outils : `mesure-b365226/outils/Cxx-outils.md` (C06 n'en a pas : quatre `Read` de la copie figée).
- Outils juridiques effectivement appelés :

  | Cas | Appels |
  |---|---|
  | C01 | WebFetch cnil.fr (art. 33-34) |
  | C02 | WebFetch (art. 28) |
  | C03 | WebFetch (art. 33-34) |
  | C05 | WebFetch (art. 33-34.1) |
  | C09 | WebFetch (art. 2, 4) |
  | C10 | 2 `search_articles` et 2 `get_article` Légifrance (R. 253-6, L. 252-5), 1 WebFetch (art. 12, 15) |
  | C11 | 2 WebFetch (art. 35, 9) |
  | C12 | 2 WebFetch (art. 28, chap. V) |
  | C04, C07, C08 | aucun |
  | C06 | aucun (aucun outil de ce type n'était disponible) |
