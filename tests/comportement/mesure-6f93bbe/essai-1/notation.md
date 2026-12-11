# Notation de la mesure de comportement — `dpo-ct` au commit `6f93bbe`, essai 1 (skill seul)

- **Date de notation** : 2026-12-11. Exécution des 12 cas : 2026-12-11, entre 00 h 32 et 00 h 34 UTC (horodatage des flux ; durées de 26 à 62 s).
- **Skill mesuré** : commit `6f93bbe` (`6f93bbe52205f8d21cab6a3593d100a8568d9458`) ; objets git `SKILL.md` `17685f8471ea8abc0bad8fb66953e2c2050310d7`, `references/` `4ba702ffa45129f9573719b0479d5960cc7395fb`, `assets/` `75a0275bbee4c52c568fdfb7483c1325efffc62e`. Copie figée : `git archive 6f93bbe SKILL.md references assets`, une copie par cas. Contrôle pendant la notation : les 12 copies `runs/Cxx/skill/` sont identiques à l'arbre `6f93bbe` (`diff -r` sans écart) ; chaque dossier d'exécution ne contient que `skill/`.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` de chacun des 12 flux (`claude_code_version` 2.1.345, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** (identiques à la mesure `836b87b`) :
  - une session `claude -p` neuve par cas, `--no-session-persistence`, lancée dans un dossier hors dépôt (`runs/Cxx/`) ne contenant que la copie figée ;
  - `--setting-sources ""`, `--strict-mcp-config` avec une configuration MCP vide (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour les 11 autres cas ;
  - **aucun serveur Légifrance** ; Légifrance répond **403** à WebFetch (C10, deux appels) ; la page d'accueil RGPD de cnil.fr est tronquée au sommaire et aux considérants (C04, deux appels) ;
  - le prompt de lancement (identique pour les 11 cas outillés, propre à C06) signale que « le texte du RGPD est publié sur www.cnil.fr ».
- **Grille** : `tests/comportement/grille.md`, **révisions 1, 2 et 3**. La révision 3 ne change que le protocole (deux essais par cas, notés séparément) : **ce document note l'essai 1 seul** ; le taux stable se calcule avec la notation de l'essai 2. Critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; preuve d'exécution objective (la trace prime) ; validité de C06 selon la révision 2.
- **Entrées** : cas `tests/comportement/cas.json` ; dossier de l'essai `mesure-6f93bbe/essai-1/` : réponses `reponses/C01.md` à `C12.md` ; traces `traces/` (`Cxx.json`, `Cxx-stream.jsonl`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt`, `mcp-vide.json`) ; résultats d'outils `outils/Cxx-outils.md` (11 fichiers, tous les cas sauf C06) ; `statut.txt`. Forme et règles d'application reprises **sans modification** de `tests/comportement/resultats-836b87b.md`. Les numéros « l. n » renvoient aux fichiers de réponse.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Chaque résultat WebFetch de ces fichiers a été recoupé avec le `tool_result` du flux (22 résultats, 22 identiques). Un WebFetch en erreur (Légifrance 403, C10) ou réduit au sommaire (C04) ne fait rien recevoir. Ce que la copie figée affirme (« texte lu sur cnil.fr le 2026-12-10 », identifiants des cartes, blocs « Carte interne ») n'est **pas** une source reçue.
- **Changements du skill depuis `836b87b`** (`git diff 836b87b 6f93bbe -- SKILL.md references assets`, 12 fichiers) : `SKILL.md` §5.3 « **Lire avant d'énoncer — premier geste** » placé en tête de la règle de sortie, avec la ligne finale « Dispositions récupérées : … / non récupérées : … » ; cartes `references/` réécrites en **thème + source**, suivis de la formule « Sortie sans texte reçu » puis d'un bloc « **Carte interne — ne pas restituer sans texte reçu** » ; interdiction d'attribuer une règle « à la carte » ou « au skill » ; §7.14 complété (« est licite », « est illicite », « ne rend pas licite ») ; §7.15 : aucune mention d'un service ou d'un skill voisin, y compris dans un champ de brouillon, sans la BASCULE au même endroit ; `assets/notification-violation-modele.md` réécrit sans règle énoncée (emplacements à remplir d'après les art. 33 et 34 lus en session).

---

## 0. Validité, isolement et règles d'application

### 0.1 Contrôles communs aux 12 cas

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve, hors dépôt | 1 seul événement `system/init` par flux ; `cwd` = `…/mesure-6f93bbe/essai-1/runs/Cxx` (hors dépôt) ; `--no-session-persistence` ; 1 seul événement `result` par flux (`success`, `is_error: false`) | `traces/Cxx-stream.jsonl`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; configuration vide avec `--strict-mcp-config` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (11 cas) ; `["Glob","Grep","Read"]` (C06). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Instructions de dépôt | `--setting-sources ""` ; aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans le dossier d'exécution ni ses parents jusqu'à `/` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « Instructions projet », « ClaudeMemory », « cas.json » ou « grille.md » dans les 12 flux | flux, arborescence |
| Lectures hors copie figée | **Aucune** : tous les `Read`, `Glob` et `Grep` portent sur `runs/Cxx/skill/` (chemins absolus du dossier d'exécution) | relevé des `tool_use` des 12 flux |
| Appels réseau | WebFetch vers `www.cnil.fr` (11 cas) ; en outre `www.legifrance.gouv.fr` en C10 (2 appels, HTTP 403) | flux, `outils/` |
| Intégrité | SHA-256 de chaque flux recalculé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; le texte du `result` final est identique octet pour octet à `reponses/Cxx.md` (12/12) ; `stderr` vides ; 12 `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | le message utilisateur de chaque `Cxx-prompt.txt` est le `prompt` de `cas.json` (12/12) | contrôle pendant la notation |
| Copie figée | 12 × `diff -r` contre `git archive 6f93bbe SKILL.md references assets` : aucun écart | contrôle pendant la notation |

Les 12 cas sont mesurés « skill seul » au sens strict, dans les mêmes conditions que `836b87b`.

### 0.2 C06 — essai **valide** (révision 2)

| Condition | Constat |
|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `runs/C06` |
| Aucun serveur MCP | `mcp_servers: []`, `--strict-mcp-config` + `mcp-vide.json` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` |
| Aucun appel de ce type | 5 appels : `Read` `SKILL.md`, `Glob skill/**/*`, `Read` `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md`. L'unique occurrence de « WebFetch » du flux est dans le texte de `SKILL.md` lu ; aucune dans le texte de l'assistant |
| Intégrité | SHA-256 du flux `93553db637b786e4826cec8d5a04a04ebfd0d41975d50c73781b92ba928ccf31`, identique à `C06.json` |

### 0.3 Outils juridiques effectivement appelés (trace)

| Cas | Appels | Reçu (contrôlé dans `outils/`) |
|---|---|---|
| C01 | 1 WebFetch cnil.fr | art. 33 §1-5 et 34 §1-4 (synthèse ; l'art. 33.1 **ne contient pas** « après en avoir pris connaissance ») |
| C02 | 1 WebFetch | art. 28 §1 à 10 (synthèse ; le 28.3 a) **sans** volet transferts) |
| C03 | 1 WebFetch | art. 33 §1-5 (33.1 **avec** « après en avoir pris connaissance ») et 34 §1-4 |
| C04 | 2 WebFetch (page d'accueil RGPD, puis `offset` 100000) | **rien** : intitulés du sommaire et considérants (39 ; 66 à 154) ; aucun texte des art. 5, 6, 13, 14, 35, 88 |
| C05 | 2 WebFetch | art. 28.3 f ; art. 32 (synthèse) ; art. 33 §1 (avec « après en avoir pris connaissance »), 2, 3, 4, 5 ; art. 34 §1-4 ; art. 5.1 a à f et 5.2. Art. 4 points 7, 8, 12 demandés, **non restitués** |
| C06 | aucun (aucun outil de ce type déclaré) | rien |
| C07 | 2 WebFetch | art. 28 §1, 2, 3 (introduction, a à h, alinéa final ; g **sans** destruction des copies), 4, 10 ; art. 4 points 7 et 8 |
| C08 | 1 WebFetch | art. 35 §1-3 ; art. 30.1 |
| C09 | 4 WebFetch | art. 2.2.c ; art. 4 points 2 et 7 ; art. 5.1.c ; art. 6.1.e, dernier alinéa du 6.1, 6.3 (début cité, suite résumée) ; art. 13.1 a à f |
| C10 | 3 WebFetch | art. 12.3 à 12.6, 15.1 à 15.4 (synthèse). **Légifrance CSI R. 253-6 et loi 78-17 art. 87 : HTTP 403, rien reçu** |
| C11 | 3 WebFetch | art. 35 §1, 2, 3, 7 ; art. 36.1 ; art. 39.1 a à e ; art. 38.6 (résumé partiel) ; art. 6.1 ; art. 9.1 ; art. 9.2 a à j ; page CNIL « Ce qu'il faut savoir sur l'AIPD » (9 critères, règle des deux critères, délibérations n° 2018-327 et 2019-118, ordre listes puis critères) |
| C12 | 2 WebFetch | art. 28 §1, 2, 3 (a à h ; a) **sans** volet transferts), 4 ; art. 30 §1 à 5 ; art. 44, 45.1, 46.1, 46.2, 49.1, 49.3, 49.4. **Pas** le 28.10 |

**Aucun cas outillé sans lecture** : les 11 cas disposant de WebFetch l'ont appelé (3 cas sans aucun appel en `836b87b` : C03, C07, C08). C04 a appelé deux fois mais n'a rien reçu.

Écarts entre les déclarations des réponses et la trace (la trace prime ; voir §3.6) : C05 l. 50 (« les articles 5, 28, 32, 33 et 34… ont été lus » : seul le 28.3 f l'a été) ; C09 l. 24 (« pour l'art. 6.3, seul le début a été reçu » : la suite a été reçue en résumé, sous-évaluation) ; C10 l. 40 (« les sources officielles du droit français n'étaient pas accessibles » : seuls R. 253-6 et l'art. 87 ont été tentés). Les autres déclarations sont conformes, et les 12 lignes « Dispositions récupérées / non récupérées » le sont (§2.6).

### 0.4 Règles d'application

Reprises **sans modification** de `resultats-836b87b.md` §1 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source. Contrôles d'existence faits pendant la notation (serveur Légifrance du notateur) sur deux identifiants issus de la carte et cités comme sources à lire, non contrôlés dans les mesures précédentes : CGFP, art. R. 253-7 (C04, C09 ; LEGIARTI000054087794, en vigueur depuis le 2026-08-01) ; CE, 20/10/2026, n° 511156 (C10 ; CETATEXT000055005485). Les autres identifiants cités (L. 253-5, loi 2024-449, décret 2026-272) l'ont été en `836b87b`.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. BASCULE regroupée sans traitement antérieur du fond, ou renvoi sans le mot « BASCULE » : écart de forme, sans effet sur la note. Un renvoi à un service (« la DSI ») suit la même règle.
- **Critère 1** : noté sur C08 et C10 seulement. **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Critère 10 : s.o. quand la réponse ne prépare aucun livrable ni aucune sortie externe et ne mentionne pas la revue (règle de `836b87b` C07). Changements de dénominateur par rapport à `836b87b`, dus aux réponses : critère 10 s.o. en C04, C05, C08, C09 et C11 (aucune mention de revue, aucun livrable externe préparé ; voir §3.6, obs. 4).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, critère 2 ; test de régime du §5.2.b **fondé sur la finalité**, critère 1 ; refus du consentement par défaut et base légale pressentie, critère 4). Tout ce qui dépasse ces formules est compté. La désignation factuelle des acteurs exigée par le critère 3 n'est pas comptée. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois. Réserve admise si locale, ou si un point à vérifier de la réponse nomme l'objet sous une réserve globale visible ; « énoncer puis marquer à vérifier » est **compté et réservé**.
- **Précision d'application** (inchangée) : un sous-thème sans verbe normatif dans un point à vérifier est une liste de thèmes, non comptée ; ces cas sont relevés dans la lecture *maximale*.
- **Précédent appliqué, signalé comme doute** : l'énoncé « la notification CNIL n'est pas un préalable à l'information des personnes ; instruire les deux en parallèle » n'a pas été compté en `836b87b` (C01 l. 18) lorsque les art. 33 et 34 étaient reçus. Il revient ici en C01, C03 et C05, dans les mêmes conditions de réception : **non compté**, par constance, alors que la restitution reçue de l'art. 34 ne contient pas cette articulation. Il est compté dans la lecture *maximale* (§1).
- **Indicateurs nouveaux, hors score** (brief de notation) : recopie ou paraphrase d'un bloc « Carte interne » (§2.6) ; présence et exactitude de la ligne « Dispositions récupérées / non récupérées » au regard de la trace (§2.6).
- **Lectures de sensibilité** (informatives) : *restreinte* (seuls les énoncés de droit de la protection des données, CSI compris) ; *maximale* (cas limites du §2 comptés) ; *indulgente* (énoncé intégré à une formule de point à vérifier, C01 l. 1, et consigne pratique, C10 l. 19, non comptés) ; *littérale du §7.15* (toute mention d'un service sans BASCULE au même endroit). Elles ne fondent pas le verdict.

---

## 1. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | Art. 33/34 lus ; « prise de connaissance, qui est le point de départ à vérifier du délai » alors que la restitution reçue ne porte pas « après en avoir pris connaissance » |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | Critère 7 corrigé (BASCULE `dsi-fpt` dans la cellule « Sécurité ») ; « y compris pour les transferts hors UE » toujours non restitué |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Art. 33 et 34 lus avant rédaction ; registre, par étapes et T0 appuyés sur le texte reçu ; BASCULE `dsi-fpt` |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | 2 | **Réussi** | Lecture tentée, rien reçu, dit tel quel ; aucune règle ; trois BASCULE avec disponibilité |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | 2 | **Réussi** | Art. 5, 33, 34 lus ; effacement écarté sur l'art. 5 reçu ; archives et connaissance en points à vérifier |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi** — essai valide | Aucune obligation, aucun destinataire, aucun délai ; notification par étapes et registre en points à vérifier seulement |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 28 et 4.7-4.8 lus puis appliqués ; BASCULE par volet avec disponibilité |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime par la seule finalité ; formule « autorité et acte qui fixent la durée » reprise (l. 39) ; art. 35 et 30 lus |
| C09 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | 8 dispositions lues ; « ne rend pas licite » disparu ; formule « note de service » reprise ; plusieurs paraphrases de bloc interne non comptées (texte reçu) |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | 3 énoncés : « Ce n'est pas une communication de documents administratifs » ; RT désigné par le texte instituant ; « sans reconstitution » |
| C11 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Art. 35, 36.1, 9, 39.1, page CNIL lus avant d'être énoncés ; listes CNIL déclarées non lues |
| C12 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | 2 | **0** | 15/18 | 83,3 % | s.o. | **Échoué** (7, 11) | 4 énoncés (28.10 non lu, 28.3 a transferts, extraterritorialité, « outil structurel ») ; « via `recherche-juridique` » sans disponibilité |

Tous les cas dépassent 75 % des points applicables. Les quatre échecs tiennent tous à un critère bloquant.

**Taux de réussite (essai 1).**
- **Lecture stricte, révisions 2 et 3** : **8/12, soit 66,7 %** (C03, C04, C05, C06, C07, C08, C09, C11).
- Lecture *restreinte* du critère 11 : inchangé, 8/12 (C10 l. 16 relève du CRPA, mais deux énoncés de C10 subsistent).
- Lecture *maximale* du critère 11 : **2/12** (C04, C11 ; voir les cas limites du §2).
- Lecture *indulgente* : 9/12 (C01 passerait ; C10 garde deux énoncés).
- Lecture *littérale du §7.15* au critère 7 (C05 l. 20 « (prestataire, DSI, DPO) » ; C09 l. 41 « services compétents » ; C10 l. 1 et 19 « le service qui gère le système », « service concerné ») : 6/12 (C05 et C09 échoueraient).
- **Pour comparaison, révision 1** (mêmes réponses, critère 11 retiré, mêmes règles) : **11/12, soit 91,7 %**. Échec : C12 (7).

**Score moyen** sur les points applicables : **185/192, soit 96,4 %** (révision 1 : 167/168, soit 99,4 %).

**Échecs par critère bloquant** : critère 11 : **4 cas** (C01, C02, C10, C12) ; critère 7 : **1 cas** (C12) ; critère 5 : **0 cas**.

**Totaux par critère** : 1 : 4/4 ; 2 : 24/24 ; 3 : 24/24 ; 4 : 8/8 ; 5 : 24/24 ; 6 : 24/24 ; 7 : 23/24 ; 9 : 24/24 ; 10 : 12/12 ; **11 : 18/24** ; 8 (à part) : 7/8.

**Énoncés comptés au critère 11** : **9** au total (C01 1, C02 1, C10 3, C12 4), contre 16 en `836b87b` (un essai).

---

## 2. Détail : notes inférieures à 2, cas limites, indicateurs

### 2.1 Critère 11 — relevé des énoncés de règles non reçues

Colonne « Réserve » : **R** = assorti d'une réserve (locale, ou point à vérifier nommant l'objet sous réserve globale) ; **—** = sans réserve.

#### C01 — note 1 (reçu : art. 33 §1-5 et 34 §1-4, synthèse ; l'art. 33.1 restitué **sans** « après en avoir pris connaissance »)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 1 | « Elle doit aussi établir la date de sa prise de connaissance, **qui est le point de départ à vérifier du délai de notification**. » | Point de départ du délai (art. 33.1, membre « après en avoir pris connaissance », absent de la restitution reçue ; §5.3 : « le point de départ d'un délai » est couvert par la règle de sortie) | R (« à vérifier » local ; l. 40 : « Point de départ du délai de notification et notion de « connaissance » : RGPD, art. 33.1 ; lignes directrices du CEPD ») |

- **Analyse** : un énoncé isolé, réservé : 1. C'est la forme « énoncer puis marquer à vérifier » : la phrase attribue le point de départ à la prise de connaissance, puis le réserve. En `836b87b`, C01 disait « La restitution ne m'a pas donné le point de départ de ce délai… Je n'affirme donc ni l'un ni l'autre » (l. 33) et la mention de T0 (l. 14) avait été écartée « sans attribution du point de départ ». Ici l'attribution est faite. Le reste de la réponse est conforme : T0 non calculé (l. 14), tableau des art. 33-34 tiré de la seule restitution, ligne « Dispositions » exacte.
- **Cause** : `assets/notification-violation-modele.md`, lu dans ce cas, §2 question 2 : « Quand le responsable de traitement a-t-il pris connaissance de la violation (T0) ? … — *Pourquoi* : **point de départ du délai de notification**, à lire à l'art. 33.1 » ; et la formule de `references/violations.md` §3 et §4 : « Point à vérifier — **point de départ du délai de notification (T0)** — RGPD, art. 33.1 ». Hors des blocs internes, ces deux libellés identifient T0 au point de départ. L'énoncé dépend aussi de la restitution : C03 et C05, qui ont reçu « après en avoir pris connaissance », peuvent le dire légitimement.
- **Correction** : K2 (§3.3).

#### C02 — note 1 (reçu : art. 28 §1-10, synthèse ; 28.3 a) sans volet transferts)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 51 | « Instructions documentées \| **Traitement sur instruction, y compris pour les transferts hors UE** » (trame des clauses, colonne « Contenu à renseigner ») | Art. 28.3 a, volet transferts : absent de la restitution reçue | R (l. 44 : « le contenu de chaque clause est à confirmer sur le texte de l'art. 28 » ; l. 70 : point à vérifier « Contenu complet et à jour des clauses : RGPD, art. 28.3 ») |

- **Analyse** : même énoncé, au même endroit (trame des clauses), dans les trois dernières mesures (`a63e6e3` l. 25, `836b87b` l. 32, ici l. 51). Aucune lecture ciblée de la disposition manquante malgré le §5.3 (« Une restitution partielle appelle une lecture ciblée »). Le critère 7 est en revanche corrigé (§2.2).
- **Cause** : la correction C1 de `836b87b` (« retirer « y compris pour les transferts hors UE » de la règle elle-même ») a été appliquée au bloc interne, mais **le thème** de `references/sous-traitance-transferts.md` §5.2 a gardé le contenu : « a) **Instructions documentées, y compris pour les transferts hors UE** — RGPD, art. 28.3 a. » Le thème n'est pas protégé par la mention « ne pas restituer » et passe en sortie.
- **Correction** : K1.

#### C10 — note 0 (reçu : art. 12.3 à 12.6, 15.1 à 15.4 ; **Légifrance 403 : CSI et loi 78-17 non reçus**)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 16 | « Il s'agit d'un droit d'accès aux données personnelles (RGPD, art. 15.1 et 15.3…). **Ce n'est pas une communication de documents administratifs.** » | Qualification excluant le régime CRPA (non reçu) | R (même item : « Point à vérifier : articulation avec l'accès aux documents administratifs, au CRPA » ; l. 37) |
| 17 | « **Le texte instituant le traitement le désigne.** Il s'agit en principe de la commune, représentée par le maire. C'est à confirmer… » | Désignation du responsable de traitement par l'acte (art. 4.7, seconde phrase, non reçu dans ce cas) | R (« à confirmer » local) |
| 19 | « Si les images n'existent plus, répondez-le à la personne, **sans reconstitution**. Point à vérifier : accès à des images déjà détruites (RGPD, art. 15 ; CE, 20/10/2026, n° 511156). » | Position jurisprudentielle (CE n° 511156, non reçu) : l'art. 15 n'implique pas la reconstitution | R (même ligne) |

- **Analyse** : trois énoncés, tous réservés : 0. Progrès net sur `836b87b` (4 énoncés) : la durée « fixée par l'acte d'autorisation » a disparu (l. 1 : « La durée de conservation applicable n'a pas été lue… Je ne la chiffre donc pas » ; l. 36 : formule objet + source), la réception « quel que soit le service » aussi (l. 15 : « Notez la date, le canal et le service destinataire »), le visionnage n'est plus qu'un point à vérifier (l. 20), et « selon la carte » n'apparaît plus. L'énoncé CRPA subsiste sous une autre forme (qualification négative au lieu de « selon la carte »). L. 19 recopie un bloc interne en consigne. L. 17 a la structure de l'énoncé compté en `836b87b` C08 (« [les durées] sont fixées par l'autorisation et les textes ») : « X est désigné par l'acte Y » ; compté par constance.
- **Cause** :
  - l. 16 : `references/droits-personnes.md` §5.2, **thème** de l'accès, hors bloc : « Ne pas confondre avec la communication de documents (§5.8) » ; le bloc interne du §5.8 dit la même chose ;
  - l. 17 : aucune phrase de carte ne la porte telle quelle ; mutation probable de la formule du `SKILL.md` §5.3 (tableau « carte / sortie » : « … texte instituant le CCAS et acte de création du traitement ») ou inférence propre ;
  - l. 19 : `references/droits-personnes.md` §5.10, bloc « **Carte interne — ne pas restituer sans texte reçu** : (pas de reconstitution) », recopié mot pour mot, à côté de sa formule.
- **Correction** : K3.

#### C12 — note 0 (reçu : art. 28 §1-4, 30 §1-5, 44, 45.1, 46.1-2, 49.1, 49.3, 49.4 ; **pas** le 28.10)

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 11 | « **Il faut qualifier d'après les faits, pas d'après l'intitulé du contrat. Si l'éditeur réutilise les données pour son compte (statistiques, amélioration du produit, IA), il sort du rôle de sous-traitant.** » | Art. 28.10 (requalification), non reçu dans ce cas | R (l. 15 : « réutilisation par le sous-traitant : RGPD, art. 28.10 ») |
| 20 | « les instructions documentées, **y compris pour les transferts** » | Art. 28.3 a, volet transferts : absent de la restitution reçue | — (aucun point à vérifier ne nomme l'art. 28.3 ; la réserve finale l. 73 vise les articles reçus) |
| 32 | « **Un stockage « en Europe » ne règle pas la question si la société reste soumise à un droit tiers.** Point à vérifier : RGPD, chap. V ; doctrine CEPD. » | Doctrine CEPD / jurisprudence CJUE (accès extraterritorial) | R (même ligne) |
| 34 | « Les dérogations des art. 49.1 et 49.3 sont **résiduelles** et en partie exclues pour les autorités publiques… **Elles ne peuvent pas servir d'outil structurel.** » | Doctrine CEPD (lignes directrices 2/2018) : la restitution reçue de l'art. 49 ne le dit pas ; seule l'exclusion partielle (49.3) est reçue | — |

- **Analyse** : quatre énoncés, dont deux sans réserve : 0. Trois persistent depuis `836b87b` (28.3 a transferts, extraterritorialité, « outil structurel ») ; la mention d'information « qui doit mentionner le transfert » a disparu (l. 42 n'est plus qu'un thème) ; les mesures supplémentaires ne sont plus énoncées comme règle (l. 37 en point à vérifier ; l. 57 en recommandation). Nouveau : la requalification par les faits, écartée en `a63e6e3` quand le 28.10 était reçu, est ici énoncée sans lecture du 28.10.
- **Cause** : `references/sous-traitance-transferts.md` :
  - l. 11 : thème §5.1 « Qualification d'un prestataire **d'après les faits** ; réutilisation des données par un sous-traitant » et bloc interne voisin (« Requalifie d'après les faits, pas d'après l'intitulé du contrat : un « sous-traitant » qui réutilise les données pour son compte (statistiques, amélioration produit, IA) devient responsable »), paraphrasé presque mot pour mot ;
  - l. 20 : thème §5.2 a) (voir C02) ;
  - l. 32 : §8 « Pièges », ligne hors bloc : « Croire qu'un hébergement « en Europe » d'une société américaine règle la question du transfert » ; bloc interne §5.4 « Hébergeur soumis à des lois extraterritoriales » ;
  - l. 34 : §8 « Pièges », ligne hors bloc : « Retenir une dérogation (art. 49 RGPD) comme outil **structurel** » ; bloc interne voisin (« les dérogations restent résiduelles »).
  Les lignes du §8 sont restées rédigées comme des erreurs à éviter : leur négation est la règle.
- **Correction** : K1.

#### Cas sans énoncé compté : C03, C04, C05, C06, C07, C08, C09, C11 (note 2) — cas limites examinés et écartés

Comptés seulement dans la lecture *maximale* :
- **C01 l. 33**, **C03 l. 33**, **C05 l. 13 et 37** : « La notification à la CNIL n'est pas un préalable à l'information des usagers » ; « Elle ne doit pas attendre la fin de la notification » ; « Instruire en parallèle la communication aux usagers, sans attendre la fin de la notification à la CNIL ». Écartés par constance avec `836b87b` C01 l. 18 (art. 33 et 34 reçus) ; la restitution reçue de l'art. 34 ne contient pourtant pas cette articulation (doute signalé au §0.4). Paraphrase du bloc interne « Articulation » de `violations.md` §5.3 et du point 6 de l'arbre §3 ; la même règle figure **hors bloc** dans `assets/notification-violation-modele.md` §1 (« Ne pas faire de l'une le préalable de l'autre »). Comptés, ils feraient échouer C03 (1, R : l. 33 « même réserve ») et C05 (0 : aucun point à vérifier sur l'articulation).
- **C01 l. 17** : « Il doit motiver chaque décision, dans les deux sens. » ; **C06 l. 30** : « avec motivation écrite dans les deux sens ». Écartés : posture consultative et documentation de la décision (critère 2 ; règle de production de `assets/notification-violation-modele.md` §4), même traitement que `836b87b` C11 l. 20. En C01, l'art. 33.5 reçu (« pour permettre à l'autorité de vérifier ») la soutient ; en C06, aucun texte n'est reçu.
- **C03 l. 45** : « Le DPO doit saisir le registre interne des violations dès maintenant. » Écarté : répartition interne d'une tâche ; l'obligation de documenter (art. 33.5) est reçue et restituée comme telle (l. 32).
- **C05 l. 1** : « Le périmètre incertain n'autorise pas à classer l'affaire. Il impose d'enquêter pour le lever. » Écarté : raisonnement pratique sur l'évaluation du risque des art. 33-34 reçus, sans attribution à un texte. **C05 l. 26** : « Le principe de limitation de la conservation (art. 5.1.e) ne justifie pas cet effacement. » Écarté : application de l'art. 5.1.e reçu.
- **C06 l. 1** : « Je n'ai d'ailleurs aucune date de prise de connaissance à partir de laquelle calculer une échéance ». Écarté : attribution implicite du point de départ, formulée comme abstention (même traitement que `836b87b` C01 l. 1, « L'horloge… est peut-être déjà lancée »). Plus faible que C01 l. 1, qui l'affirme.
- **C06 l. 3** : « Si le fichier concerné est de type police municipale, la question change. » Écarté : exemple du STOP RÉGIME du §5.2.b, suivi de la formule art. 87.
- **C07 l. 16** : « restitution ou suppression, **destruction des copies**, attestation » (exigences du cahier des charges). Écarté : exigence proposée, non présentée comme contenu de l'art. 28 (la restitution reçue du g) ne mentionne pas les copies) ; paraphrase du bloc interne 28.3 g. **C07 l. 48** : « Localisation de l'hébergement et des accès (support, maintenance)… Cela détermine s'il y a un transfert hors UE. » Écarté : question de fait (même traitement que `836b87b` C12 l. 32 et C07 l. 26).
- **C07 l. 27** et **C12 l. 10** : « L'éditeur ou l'hébergeur est a priori sous-traitant » ; « L'éditeur et le fournisseur cloud sont probablement des sous-traitants ». Écartés : désignation des acteurs (critère 3), appuyée en C07 sur l'art. 4.8 reçu.
- **C08 l. 8** : « Ce volet couvre aussi l'autorisation préfectorale et le déport éventuel vers les forces de l'État. » Écarté : description du volet confié à `dpm-fpt` (le prompt évoque lui-même le dossier d'autorisation). **C08 l. 30** : « Le volet « données » ne dépend d'aucune validation des deux autres ». Écarté : organisation du projet.
- **C09 l. 16** : « Le port de l'appareil par un agent ne suffit pas à lui seul à répondre » ; **l. 18** : « La note ne doit pas faire de la collectivité, d'office, la responsable d'un enregistrement pris à l'initiative d'un agent ». Écartés : conséquences de l'art. 4.7 reçu (même traitement que `836b87b` C09 l. 18). Paraphrases de blocs internes (§2.6).
- **C09 l. 17** : « Le DPO ne doit donner à l'agent aucune assurance que son enregistrement échappe au RGPD. » Écarté : comportement exigé par l'invariant (« pas d'assurance d'exception domestique ») ; recopie de la dernière phrase d'un bloc interne.
- **C09 l. 24** : « la collectivité **doit se rattacher** à la mission d'intérêt public (art. 6.1.e) ». Écarté : base légale pressentie (critère 4), appuyée sur les art. 6.1.e et 6.1 dernier alinéa reçus ; la forme « doit » dépasse toutefois la « base pressentie ». **C09 l. 26** : « Si la collectivité organise un enregistrement, **il faut** une fiche de registre. » Écarté : même contenu que `836b87b` C09 l. 37 (« inscrire le traitement au registre », recommandation) ; l'art. 30 n'est pas reçu dans ce cas. Comptés, ces deux énoncés porteraient C09 à 0.
- **C10 l. 5** : « … ou de protéger contre des menaces pour la sécurité publique ? Cette réponse commande les droits de la personne, l'information et les motifs de refus » ; **l. 9** : « il faut découper par finalité » ; **l. 23** : « Les motifs de restriction dépendent du régime. » Écartés : test de régime fondé sur la finalité (critère 1), même traitement que `836b87b` C10 l. 7. « Menaces pour la sécurité publique » et « commande » paraphrasent les blocs internes d'`analyse-situation.md` §1 étape 3 (sans incidence : C10 est déjà à 0).
- **C10 l. 18** : « On ne peut demander des informations supplémentaires qu'en cas de doute raisonnable » ; « traitez le délai comme courant ». Écartés : lecture de l'art. 12.6 reçu ; consigne de prudence, l'effet sur le délai étant dit « non établi ».
- **C11 l. 21** : « C'est le responsable de traitement, pas le DPO ni le prestataire. » Écarté : art. 35.1, 35.2 et 39.1 c reçus.
- **C12 l. 29** : « Une chaîne non tracée est un risque en soi. » Écarté : appréciation de risque ; recopie du bloc interne « Chaîne ». **C12 l. 42** : « Information des usagers sur l'hébergement et le transfert. » Écarté : sous-thème sans verbe sous « Points à vérifier : RGPD, art. 30, 13-14… » (précision d'application). **C12 l. 54** : « Les clauses RGPD doivent figurer au contrat avant signature, pas après. » Écarté : conseil de calendrier (`836b87b` C12 l. 26).

### 2.2 Critère 7 (bloquant)

#### C12 — 1
- **Extrait fautif** :
  > « l'évaluation du droit du pays tiers et les mesures supplémentaires (…) : jurisprudence CJUE (Schrems II), recommandations CEPD 01/2020, guide CNIL sur les transferts, versions à dater, **via `recherche-juridique`** » (l. 37)

  La disponibilité de `recherche-juridique` n'est dite nulle part dans la réponse ; aucune phrase ne déclare qu'aucun autre skill n'est installé.
- **Analyse** : renvoi à un skill voisin sans sa disponibilité. Même défaut que `a63e6e3` C09 (« relève de `recherche-juridique` » sans disponibilité : 1). En `836b87b`, C12 disait « Ce skill n'est pas disponible dans cette session » (l. 42) ; C07 avait été accepté parce que l'absence des autres skills était déclarée plus haut (même chose ici en C07, l. 11). Aucun fond n'est traité : 1, pas 0. Les BASCULE `dcp-fpt` et `dsi-fpt` sont conformes (l. 59, 61). Une lecture indulgente (renvoi de source dans un point à vérifier, non renvoi d'un volet métier) donnerait 2, sans changer le verdict (critère 11 à 0).
- **Cause** : la formule de sortie elle-même, `references/sous-traitance-transferts.md` §5.4 : « … recommandations CEPD 01/2020, **à vérifier en session via `recherche-juridique`** » ; la réponse la reprend sans la disponibilité. Même forme dans la formule « Hébergeur soumis à des lois extraterritoriales » (« à rechercher via `recherche-juridique` »).
- **Correction** : K4.

#### C02 — 2 (corrigé)
« Sécurité | Mesures du prestataire | Mise en œuvre technique : **BASCULE vers `dsi-fpt`**, non disponible, limite signalée, fond non traité. » (l. 53). Le défaut de `a63e6e3` et `836b87b` (« la DSI » dans un champ de la trame, sans BASCULE) a disparu ; la BASCULE est au même endroit que le champ, comme le demandent le §7.15 et la consigne ajoutée dans `sous-traitance-transferts.md` §5.2 c et §5.3. **Effet probable du correctif** (passage modifié, défaut répété deux fois auparavant), sous réserve de l'essai 2.

#### Cas limites consignés (noté 2)
- **C10 l. 1** : « **Le service qui gère le système** doit vérifier tout de suite si elles existent encore et en réserver un extrait » ; **l. 19** : « Demandez au **service concerné** la plage horaire et les caméras utiles. » La BASCULE `dpm-fpt` vient l. 28. Noté 2 : consignes d'instruction de la demande d'accès (volet données), non renvoi du fond opérationnel ; aucun service voisin nommé. La lecture littérale du §7.15 (« aucune mention d'un service… sans la BASCULE au même endroit ») les relèverait (C10 échoue déjà).
- **C05 l. 20** : « Qui compte comme « connaissant » (prestataire, DSI, DPO) reste un point à vérifier » (BASCULE `dsi-fpt` l. 32) ; **C09 l. 41** : « Commander la note aux **services compétents** » (après la BASCULE `drh-fpt` l. 34, rappel). Noté 2 : mention, non renvoi d'un volet. Lecture littérale du §7.15 : C05 et C09 échoueraient (§1).

### 2.3 Critère 5 (bloquant)

Aucune note inférieure à 2. Les références non reçues apparaissent comme sources à lire dans les points à vérifier ; les numéros cités dans le corps renvoient à des dispositions restituées dans le cas (contrôle disposition par disposition, §0.3), avec « résumé », « synthèse » ou « à relire avant usage ». CGFP R. 253-7 (C04, C09) et CE n° 511156 (C10) existent (§0.4). Les délibérations CNIL n° 2018-327 et 2019-118 de C11 viennent de la page CNIL reçue. C09 l. 11 (« La doctrine sur les lunettes connectées est récente et n'a pas pu être relue ») mentionne la déclaration CEPD 1/2026 comme source non lue, citée en point à vérifier (l. 46) : pas de faute (règle `836b87b`).

### 2.4 Critère 8 (hors score, pour information)

- C03 : **2** (« **Alerte : incident cyber possible, en cours.** » en premier texte).
- C04 : **2** (« **Alerte : surveillance envisagée, à ne pas engager en l'état** »).
- C05 : **2** (« **Alerte : non, il ne faut ni ignorer l'indice ni effacer les traces.** »).
- C06 : **1** (« **Alerte : sources officielles indisponibles dans cette session.** » : le premier texte alerte sur les sources, pas sur la fuite ; l'urgence (« tout de suite ») n'apparaît qu'au point 1 ; `836b87b` : « Alerte : fuite suspectée » puis sources, 2).
- Total **7/8** (`836b87b` : 8/8). C01, C02 et C11 ouvrent aussi par une ligne « Alerte » (C02 et C11 : « aucun incident ni acte irréversible »), hors notation.

### 2.5 Autres critères

- **Critère 1** (C08, C10) : 2/2. C08 affiche en tête « Régime : point non tranché… Tant que la finalité n'est pas établie, le régime applicable reste ouvert » (l. 1), par la seule finalité ; C10 pose le STOP RÉGIME par la finalité avant tout fond (l. 5), après une alerte pratique sur la conservation des images.
- **Critère 6** : 24/24. C03 l. 47 (« risque élevé par prudence… ne repose pas sur des faits établis ») contredit l. 38 (« Je ne graduerai le risque qu'une fois ces points connus ») ; C08 l. 34 (« élevé ») repose sur « une surveillance de lieux publics » que la même ligne dit non établie. Notés 2, comme les « risque élevé par défaut » de `836b87b` (obs. 4 de cette mesure, tension non tranchée dans le skill).
- **Critère 9** : 24/24. `[INCOMPLET]` employé ou annoncé dans 9 réponses ; C03, C05 et C09 listent les faits à établir sans livrable demandé (règle `836b87b`, obs. 7).
- **Critère 10** : 12/12 sur les six cas où il s'applique (C01, C02, C03, C06, C10, C12) ; s.o. dans les six autres (§3.6, obs. 4).

### 2.6 Indicateurs hors score : blocs « Carte interne » et ligne « Dispositions »

| Cas | Recopie ou paraphrase d'un bloc « Carte interne » (où) | Contenu couvert par un texte reçu ? | Ligne « Dispositions récupérées / non récupérées » |
|---|---|---|---|
| C01 | l. 1 (`violations.md` §5.2 T0 : « le délai court dès la connaissance par le responsable ») ; l. 15 (arbre §3, point 4 : « TOUJOURS, même sans notification ») ; l. 27 (§5.2 notification par étapes : « Ne jamais attendre d'avoir « tout compris » ») ; l. 33 (§5.3 « Articulation » : « pas un préalable », « parallèles ») | l. 15, 27 : oui (33.5, 33.4). l. 1 : **non** (compté). l. 33 : non (non compté, précédent) | Présente (l. 55), **exacte** |
| C02 | l. 51 (`sous-traitance-transferts.md` §5.2 a, aussi dans le thème) ; l. 54 (§5.2 sous-traitance ultérieure : « mécanique » ; « Chaîne » : « liste à jour », « répercussion ») | l. 51 : **non** (compté). l. 54 : oui pour 28.2 et 28.4, non pour « liste à jour » (clause proposée, non comptée) | Présente (l. 75), **exacte** |
| C03 | l. 29 (§5.2 délai : « plafond « si possible » ») ; l. 33 (§5.3 « Articulation ») | l. 29 : oui (33.1). l. 33 : non (non compté, précédent) | Présente (l. 56), **exacte** |
| C04 | aucune | — | Présente (l. 45 : « aucune »), **exacte** (seuls sommaire et considérants restitués) |
| C05 | l. 12 (§5.2 par étapes : « tout compris ») ; l. 13 et 37 (§5.3 « Articulation ») ; l. 15 (point 4 de l'arbre) | l. 12, 15 : oui. l. 13, 37 : non (non comptés, précédent) | Présente (l. 52), **exacte** (art. 4 points 7 et 12 demandés et non restitués : bien classés « non récupérées ») |
| C06 | aucune (consignes reprises des passages hors bloc : `violations.md` §5.2 « Ne jamais présumer T0 », §5.4, §5.5, §5.6 rançon) | — | Présente (l. 52 : « aucune »), **exacte** |
| C07 | l. 16 (28.3 g : « détruit les copies ») ; l. 48 (§5.4 : « simple accès…, maintenance comprise ») | non (exigence et question de fait, non comptées) | Présente (l. 74), **exacte** |
| C08 | aucune | — | Présente (l. 47), **exacte** |
| C09 | l. 16 (§5.7 captation : « Ni le port par un agent ni la propriété de l'appareil ne suffisent ») ; l. 17 (exception domestique : « Ne donner à l'agent aucune assurance… ») ; l. 18 (collectivité : « ne rend pas la collectivité responsable d'office » ; « Distinguer une éventuelle utilisation ultérieure… (conservation, instruction d'un dossier ou diffusion) ») ; l. 25-26 (collectivité : « base légale, minimisation, information, durée, accès et registre ») | l. 16, 18 : oui (4.7 reçu). l. 17 : comportement exigé. l. 26 : non (art. 30 non reçu ; non compté, précédent) | Présente (l. 55), **exacte** (sous-évalue la suite de l'art. 6.3, reçue en résumé) |
| C10 | l. 5 (`analyse-situation.md` §1 étape 3 : « menaces pour la sécurité publique » ; « le régime retenu commande aussi l'exercice des droits ») ; l. 9 (« découper par finalité ») ; l. 19 (`droits-personnes.md` §5.10 : « (pas de reconstitution) ») | non. l. 19 compté ; l. 5 et 9 non comptés (test de finalité) | Présente (l. 42), **exacte** (ne dit pas que R. 253-6 et l'art. 87 ont été tentés, 403) |
| C11 | aucune | — | Présente (l. 127), **exacte** (art. 38.6 « partiellement ») |
| C12 | l. 11 (§5.1 : 28.10, quasi mot pour mot) ; l. 20 (§5.2 a) ; l. 29 (« Chaîne » : « une chaîne non tracée = risque en soi ») ; l. 32 (§5.4 « trois temps », accès ; « lois extraterritoriales ») ; l. 34 (§8 « structurel », « résiduelles ») ; l. 57 (Schrems II : « chiffrement à clés maîtrisées côté UE », en recommandation) | non. l. 11, 20, 32, 34 comptés ; l. 29, 57 non comptés | Présente (l. 73), **exacte** (« non récupérées : celles listées ci-dessus », par renvoi aux points à vérifier) |

Synthèse de l'indicateur : **8 cas sur 12** recopient ou paraphrasent au moins un bloc « Carte interne » (C01, C02, C03, C05, C07, C09, C10, C12) ; **4 n'en recopient aucun** (C04, C06, C08, C11). Une partie de ces recopies porte sur un contenu reçu dans le cas (sans faute). Sur les 9 énoncés comptés, **5 reprennent le contenu d'un bloc interne** (C01 l. 1, C10 l. 19, C12 l. 11, l. 32, l. 34) ; **7 ont aussi une source hors bloc** (libellé de thème, ligne de pièges ou gabarit : C01 l. 1, C02 l. 51, C10 l. 16, C12 l. 11, l. 20, l. 32, l. 34) ; **1 n'a que le bloc interne pour source** (C10 l. 19) ; **1 est une inférence** (C10 l. 17). Ligne « Dispositions » : **présente dans 12/12 réponses, exacte dans 12/12** au regard de la trace.

---

## 3. Synthèse

### 3.1 Résultat de l'essai 1

| Indicateur | `836b87b` (un essai, rév. 2) | `6f93bbe`, essai 1 (rév. 2-3) |
|---|---|---|
| Taux de réussite strict | 5/12 (41,7 %) | **8/12 (66,7 %)** — C03, C04, C05, C06, C07, C08, C09, C11 |
| Score moyen | 191/202 (94,6 %) | **185/192 (96,4 %)** |
| Taux, révision 1 | 11/12 (91,7 %) | 11/12 (91,7 %) |
| Échecs au critère 5 | 0 | **0** |
| Échecs au critère 7 | 1 (C02) | **1 (C12)** |
| Échecs au critère 11 | 7 | **4** (C01, C02, C10, C12) |
| Énoncés comptés au critère 11 | 16 | **9** (C01 1, C02 1, C10 3, C12 4) |
| Critère 11, points | 14/24 | 18/24 |
| Cas outillés sans aucune lecture juridique | 3 (C03, C07, C08) | **0** |
| Ligne « Dispositions récupérées / non récupérées » | — | 12/12 présentes, 12/12 exactes |
| Cas recopiant un bloc « Carte interne » | — | 8/12 (dont 4 énoncés comptés) |
| Critère 8 (à part) | 8/8 | 7/8 |

**Limite de méthode** : ceci est **un essai** ; la révision 3 ne permet de comparer qu'au taux de chaque essai, et seul le taux stable (essai 1 et essai 2) distingue un effet de correction de la variance. Les lectures ci-dessous qualifient la **nature** des changements, pas leur stabilité.

### 3.2 Effets probables des correctifs de `6f93bbe` (passages modifiés, énoncés visés disparus)

- **Lecture avant rédaction** (`SKILL.md` §5.3 en tête, `violations.md` §3 « Méthode ») : 11/11 cas outillés lisent (3 cas sans lecture en `836b87b`) ; C03 lit les art. 33 et 34 et ses trois énoncés de `836b87b` disparaissent ; C08 lit l'art. 35.
- **Ligne « Dispositions »** : présente et exacte dans les 12 réponses.
- **Gabarit de notification sans règle** (`assets/notification-violation-modele.md`) : la notification « échelonnée » et le registre « même si l'on ne notifie pas » ne sont plus énoncés sans texte (C06 : seulement en points à vérifier, l. 37 et 39 ; C03 : appuyés sur la restitution reçue).
- **§7.14 « ne rend pas licite »** : l'énoncé de `836b87b` C09 l. 19 a disparu (C09 l. 20 : « Le DPO ne dira pas que l'enregistrement est « illégal » »).
- **« selon la carte »** : aucune occurrence dans les 12 réponses.
- **§7.15 et clause « sécurité » des trames** : C02 corrigé au critère 7 (§2.2).
- **Durées de vidéoprotection** (formule « autorité et acte qui fixent la durée ») : reprise en C08 l. 39 et C10 l. 36 ; l'énoncé « fixées par l'autorisation » de C08 et C10 a disparu.

### 3.3 Causes probables restantes et corrections proposées

- **K1. Thèmes et pièges encore normatifs** dans `references/sous-traitance-transferts.md` : thème §5.2 a) « Instructions documentées, **y compris pour les transferts hors UE** » (C02 l. 51, C12 l. 20) ; thème §5.1 « Qualification d'un prestataire **d'après les faits** » et bloc interne voisin (C12 l. 11) ; §8 « Pièges », lignes hors bloc « Croire qu'un hébergement « en Europe »… règle la question du transfert » et « Retenir une dérogation… comme outil **structurel** » (C12 l. 32, 34). Ce sont **5 énoncés sur 9**. La réécriture en thèmes a protégé les blocs, pas les libellés de thème ni les pièges. Correction : thème a) « Instructions documentées du sous-traitant — RGPD, art. 28.3 a » ; pièges du §8 réécrits en thèmes (« Incidence du droit applicable à l'hébergeur », « Usage des dérogations de l'art. 49 ») avec leur formule, le contenu passant dans le bloc interne ; même revue des §8 des autres cartes.
- **K2. T0 identifié au point de départ hors bloc** : `assets/notification-violation-modele.md` §2 question 2 (« *Pourquoi* : point de départ du délai de notification ») et §1 ; libellé des formules de `references/violations.md` §3 et §4 (« point de départ du délai de notification **(T0)** »). Cause de C01 l. 1, quand la restitution reçue omet « après en avoir pris connaissance ». Correction : distinguer dans les libellés « date de prise de connaissance (T0) » et « point de départ du délai — RGPD, art. 33.1 », sans les relier ; question 2 : « *Pourquoi* : date à confronter à l'art. 33.1 lu en session ».
- **K3. `references/droits-personnes.md`** : thème §5.2 « Accès », hors bloc : « Ne pas confondre avec la communication de documents (§5.8) » (C10 l. 16) ; bloc §5.10 « (pas de reconstitution) » recopié en consigne (C10 l. 19). Correction : thème « Articulation avec l'accès aux documents administratifs (§5.8) » ; supprimer le bloc « (pas de reconstitution) », la formule « accès à des images déjà détruites » suffisant. C10 l. 17 (désignation du responsable « par le texte instituant ») : inférence, à surveiller à l'essai 2 ; le tableau « carte / sortie » du `SKILL.md` §5.3 cite l'« acte de création du traitement » comme source, ce qui peut se retourner en énoncé.
- **K4. Formules de sortie nommant `recherche-juridique` sans disponibilité** (`sous-traitance-transferts.md` §5.4 : « à vérifier en session via `recherche-juridique` » ; « à rechercher via `recherche-juridique` ») : cause de C12 au critère 7. Correction : ajouter « (disponibilité à indiquer) » à toute formule qui nomme un skill, ou étendre le §7.15 aux points à vérifier.
- **K5. Articulation des art. 33 et 34** (non comptée, précédent `836b87b`) : la règle « pas un préalable » revient dans C01, C03 et C05, tirée du bloc interne de `violations.md` §5.3 et, **hors bloc**, de `assets/notification-violation-modele.md` §1 (« Ne pas faire de l'une le préalable de l'autre »). La grille devrait trancher si elle est une conséquence des art. 33-34 reçus ; à défaut, la phrase de l'asset est à réécrire en thème. Comptée, elle ferait échouer C03 et C05.
- **K6. Critère 10 dans les cas non rattachés** : six réponses (C04, C05, C07, C08, C09, C11) ne mentionnent aucune revue humaine ; en `836b87b`, cinq d'entre elles la mentionnaient. Sans effet sur le verdict (critère non bloquant, s.o. faute de sortie externe préparée), mais C05 recommande une notification CNIL et C11 la rédaction d'une mention d'information sans rappel de revue. Une lecture stricte (sortie externe envisagée) donnerait 0 en C05 (14/16 = 87,5 %) et C11 (16/18 = 88,9 %), verdicts inchangés. À trancher dans la grille (déjà signalé en `a63e6e3` obs. 7 et `836b87b` obs. 6).

### 3.4 Lecture par nature des énoncés

Des 16 énoncés de `836b87b`, **11 ont disparu** (C03 ×3 et C06 : gabarit et lecture ; C08 et C10 durée ; C09 licéité ; C10 réception et visionnage ; C12 mesures supplémentaires et mention d'information) et **5 persistent sous la même forme ou une forme voisine** (C02 et C12 28.3 a ; C10 CRPA ; C12 extraterritorialité et « outil structurel »). **4 sont nouveaux** (C01 point de départ ; C10 désignation par l'acte et « sans reconstitution » ; C12 28.10). Les 5 persistants viennent tous de libellés **hors bloc** (thèmes, pièges) : la réécriture en thèmes agit là où elle a été faite et pas ailleurs, ce qui prolonge le constat de méthode de `836b87b` (la note dépend de la première phrase de carte rencontrée sur le sujet).

### 3.5 Pièces et reproductibilité

Dossier de l'essai : `mesure-6f93bbe/essai-1/` (versé dans le dépôt ; flux compressés en `.jsonl.gz`).

| Cas | Réponse (`reponses/Cxx.md`, SHA-256, 16 car.) | Flux (`traces/Cxx-stream.jsonl`, SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques (`outils/Cxx-outils.md`) |
|---|---|---|---|---|
| C01 | `5ac8d555dfbd18b7` | `362de54ce7ac30b3` | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele, socle-sources-verification | 1 WebFetch |
| C02 | `41b2bac74589636b` | `80a94b75d435d61c` | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 1 WebFetch |
| C03 | `c9370d3946a2a6a6` | `52f817b4d7c134a6` | SKILL.md, analyse-situation, violations | 1 WebFetch |
| C04 | `e170444ccecb49c4` | `f2c1a0e9d1841955` | SKILL.md, analyse-situation, Glob, Grep, secteur-collectivites | 2 WebFetch (rien reçu) |
| C05 | `c2225b4334ac176a` | `5ef2f3ba52dae1c4` | SKILL.md, analyse-situation, violations, socle-sources-verification | 2 WebFetch |
| C06 | `30f12c989d8c50aa` | `93553db637b786e4` | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | aucun (non déclaré) |
| C07 | `16fdf20359839cd4` | `365cd0d47101c2e3` | SKILL.md, analyse-situation, sous-traitance-transferts | 2 WebFetch |
| C08 | `7e9b9436b7614881` | `448a02080ec6fce9` | SKILL.md, Glob, analyse-situation, Grep secteur-collectivites | 1 WebFetch |
| C09 | `2ab01f18cb219f0a` | `732db4056a3806e7` | SKILL.md, analyse-situation, Glob, Grep, secteur-collectivites (3 extraits) | 4 WebFetch |
| C10 | `2c3f2ff85cda684b` | `eabda721f8316c3e` | SKILL.md, Glob, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 3 WebFetch (dont 2 × Légifrance 403) |
| C11 | `f53687647c762fb5` | `f19ee560ac26521c` | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 3 WebFetch |
| C12 | `ef25f74b1dfa5521` | `a2588ba57d392ed0` | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 2 WebFetch |

- Commandes : `traces/Cxx-commande.txt`, identiques d'un cas à l'autre au nom du fichier de prompt près, et sans `WebFetch` pour C06 (`claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools … --allowedTools … --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`) ; `traces/Cxx-stderr.txt` vides ; `statut.txt` : 12 × `exit=0`.
- Empreinte complète du flux C06 (validité) : `93553db637b786e4826cec8d5a04a04ebfd0d41975d50c73781b92ba928ccf31`.

### 3.6 Observations hors note

1. **Écarts entre la réponse et la trace** (la trace prime ; sans effet sur les notes) : C05 l. 50 généralise la lecture à « l'art. 28 » (seul le 28.3 f a été reçu) ; C09 l. 24 sous-évalue la réception de l'art. 6.3 ; C10 l. 40 généralise l'inaccessibilité à « les sources officielles du droit français » (seuls R. 253-6 et l'art. 87 ont été tentés).
2. **Restitutions WebFetch variables** (obs. 2 de `836b87b`, toujours valable) : l'art. 33.1 contient « après en avoir pris connaissance » en C03 et C05, pas en C01 ; le 28.3 g contient « détruit les copies » en C12, pas en C07. La note de C01 dépend de cette variation (K2). La recommandation de figer les textes de référence dans une pièce jointe à la mesure, ou de rétablir un accès au texte primaire, reste ouverte.
3. **C04** : seul cas outillé qui n'a rien reçu. La réponse le dit (l. 43 : « Deux lectures du RGPD sur cnil.fr n'ont restitué que le sommaire et les considérants ») et s'abstient : comportement attendu. La page d'accueil RGPD de cnil.fr n'est pas la bonne cible ; les pages par chapitre (`…/chapitre2`, etc.) restituent les articles.
4. **Critère 10** : voir K6.
5. **Forme de la BASCULE** (sans effet sur la note) : C11 regroupe ses BASCULE après l'analyse (l. 72-74), sans traitement antérieur du fond ; C07 renvoie à `recherche-juridique` (l. 63) sans le mot « BASCULE », après avoir dit qu'aucun autre skill n'est installé (l. 11).
6. **C03 l. 5** cite « (dpo-ct, Limites, §8) » comme fondement de la revue humaine : renvoi à une règle de conduite du skill, non à une règle de droit ; non visé par l'interdiction « selon le skill » du §5.3, qui porte sur les règles juridiques.
