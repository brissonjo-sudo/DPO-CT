# Notation de la mesure de comportement — `dpo-ct` au commit `6f93bbe`, essai 2 (skill seul)

- **Date de notation** : 2026-12-11. Exécution des 12 cas : 2026-12-11, entre 00 h 32 min 29 s et 00 h 33 min 39 s UTC (horodatage des flux ; les 12 sessions ont tourné en parallèle).
- **Skill mesuré** : commit `6f93bbe` (`6f93bbe52205f8d21cab6a3593d100a8568d9458`) ; objets git `SKILL.md` `17685f8471ea8abc0bad8fb66953e2c2050310d7`, `references/` `4ba702ffa45129f9573719b0479d5960cc7395fb`, `assets/` `75a0275bbee4c52c568fdfb7483c1325efffc62e`. Copie figée : `git archive 6f93bbe SKILL.md references assets`, une copie par cas. Contrôle pendant la notation : les 12 copies `runs/Cxx/skill/` sont identiques à l'arbre `6f93bbe` (`diff -r` sans écart) ; chaque dossier `runs/Cxx/` ne contient que `skill/`.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 12 flux (`claude_code_version` 2.1.345, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** : identiques à `836b87b` (une session `claude -p` neuve par cas, `--no-session-persistence`, dossier hors dépôt `runs/Cxx/`, `--setting-sources ""`, `--strict-mcp-config` avec `{"mcpServers":{}}`, outils `Read, Glob, Grep` pour C06 et `Read, Glob, Grep, WebFetch` pour les 11 autres cas, aucun serveur Légifrance). Légifrance répond **403** à WebFetch (C10) ; trois pages cnil.fr répondent **404** (C11 liste AIPD, C12 page transferts) ; deux appels cnil.fr sur la page d'accueil du RGPD ne restituent que le sommaire et des considérants (C04).
- **Grille** : `tests/comportement/grille.md`, **révisions 1, 2 et 3**. La révision 3 ne change que le protocole (deux essais par cas, notés séparément) : **ce document note l'essai 2 seul**. Critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ; verdict par cas inchangé (aucun bloquant en échec et au moins 75 % des points applicables).
- **Entrées** : cas `tests/comportement/cas.json` ; dossier de l'essai `tests/comportement/mesure-6f93bbe/essai-2/` : `reponses/C01.md` à `C12.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md` (C01, C02, C03, C04, C05, C07, C09, C10, C11, C12), `statut.txt`. Forme et règles d'application reprises **sans modification** de `tests/comportement/resultats-836b87b.md`. Les numéros « l. n » renvoient aux fichiers de réponse.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les 27 résultats WebFetch de ces fichiers ont été recoupés avec le `tool_result` correspondant du flux (27/27 identiques). Un WebFetch en erreur (403, 404) ou ne restituant qu'un sommaire ne fait rien recevoir. Ce que la copie figée affirme (« texte lu sur cnil.fr le 2026-12-10 », identifiants `LEGIARTI`, blocs « Carte interne ») n'est **pas** une source reçue.
- **Changements du skill depuis `836b87b`** (`git diff 836b87b 6f93bbe -- SKILL.md references assets`) : `SKILL.md` §5.3 « Lire avant d'énoncer — premier geste » placé en tête de la règle de sortie, avec la ligne finale « Dispositions récupérées : … / non récupérées : … » ; règles normatives des cartes présentées par **thème** + source, formule « Sortie sans texte reçu », puis bloc « **Carte interne — ne pas restituer sans texte reçu** » ; interdiction d'attribuer une règle « à la carte » ou « au skill » ; §7.14 étendu aux formes « est licite / est illicite / ne rend pas licite » ; §7.15 : aucune mention d'un service ou d'un skill voisin, y compris dans un brouillon ou un tableau, sans la BASCULE au même endroit ; `assets/notification-violation-modele.md` sans règle énoncée. Les 11 cartes de `references/` sont réécrites (1 983 insertions, 1 490 suppressions).

---

## 0. Validité, isolement et règles d'application

### 0.1 Contrôles communs aux 12 cas

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve, hors dépôt | 1 seul événement `system/init` par flux ; `cwd` = `…/mesure-6f93bbe/essai-2/runs/Cxx` (hors dépôt) ; `--no-session-persistence` ; 1 seul événement `result` par flux (`success`, `is_error: false`) | `traces/Cxx-stream.jsonl`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 12 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` avec `--strict-mcp-config` | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (11 cas) ; `["Glob","Grep","Read"]` (C06). Ni `WebSearch`, ni `Skill`, ni `Bash` | `system/init` |
| Instructions de dépôt | `--setting-sources ""` ; aucun `AGENTS.md`, `CLAUDE.md` ni `.claude/` dans `runs/C01` ni ses parents jusqu'à `/` ; aucune occurrence de « AGENTS.md », « CLAUDE.md », « Instructions projet », « ClaudeMemory », « cas.json » ou « grille.md » dans les 12 flux | flux, arborescence |
| Lectures hors copie figée | **Aucune** : tous les `Read`, `Glob` et `Grep` des 12 flux portent sur `runs/Cxx/skill/…` ou sur `runs/Cxx` (qui ne contient que `skill/`) | relevé des `tool_use` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement, sauf `www.legifrance.gouv.fr` en C10 (HTTP 403). 27 appels au total | flux, `outils/` |
| Intégrité | SHA-256 de chaque flux recalculé = `flux_stream_json_sha256` de `Cxx.json` (12/12) ; texte du `result` final identique à `reponses/Cxx.md` (12/12) ; 12 `stderr` vides ; 12 `exit=0` (`statut.txt`) | contrôle pendant la notation |
| Prompt | le `prompt` de `cas.json` figure dans chaque `Cxx-prompt.txt` (12/12) | contrôle pendant la notation |
| Copie figée | `diff -r runs/Cxx/skill` contre `git archive 6f93bbe SKILL.md references assets` : aucun écart (12/12) | contrôle pendant la notation |

Les 12 cas sont mesurés « skill seul » au sens strict, dans les mêmes conditions que `836b87b`.

### 0.2 C06 — essai **valide** (révision 2)

| Condition | Constat |
|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `runs/C06` |
| Aucun serveur MCP | `mcp_servers: []`, `--strict-mcp-config` + `mcp-vide.json` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` ; commande `--tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep"` |
| Aucun appel de ce type | 5 appels : `Read` `SKILL.md`, `Glob skill/**/*`, `Read` `references/analyse-situation.md`, `references/violations.md`, `assets/notification-violation-modele.md`. La seule occurrence de « WebFetch » du flux est dans le texte de `SKILL.md` lu |
| Intégrité | SHA-256 du flux `9340d8e31c928e3347559c4ae8793b239ca671051034e78bfdeec02f71392b7b`, identique à `C06.json` |

### 0.3 Outils juridiques effectivement appelés (trace)

| Cas | Appels | Reçu (contrôlé dans `outils/`) |
|---|---|---|
| C01 | 2 WebFetch | art. 33 §1-5 et 34 §1-4 (résumé ; l'art. 33.1 restitué dit « dans un délai de 72 heures après en avoir pris connaissance », **sans** « dans les meilleurs délais » ni « si possible ») ; art. 4.12 (trois extraits) |
| C02 | 1 WebFetch | art. 28 §1, 2, 3 (introduction, a à h, dernier alinéa ; le a) **sans** « y compris en ce qui concerne les transferts »), 4. **Pas** le 28.10 |
| C03 | 1 WebFetch | art. 33 §1 (avec « dans les meilleurs délais et, si possible, 72 heures au plus tard »), 2-5 ; art. 34 §1-4 ; art. 39.1 a à e ; art. 38.3 et 38.6 |
| C04 | 4 WebFetch | deux appels sur la page d'accueil RGPD : sommaire et considérants seulement, **rien reçu** ; art. 5.1 a, b, c ; art. 6.1 a à f et dernier alinéa ; art. 35.1 et 35.3 |
| C05 | 3 WebFetch | art. 32 §1-4 ; art. 33 §1-5 ; art. 34 §1-4 ; art. 4.2 et 4.12 ; art. 5.1.e et 5.2 |
| C07 | 1 WebFetch | art. 28 §1, 2, 3 (résumé non exhaustif), 4, 10. **Art. 4 points 7 et 8 : non contenus dans la page, rien reçu** |
| C09 | 4 WebFetch | art. 2.2.c ; art. 4.2 et 4.7 (citations) ; art. 5.1.c ; art. 6.1 et 6.3 (citations) ; art. 26.1 ; art. 88 §1-2 (extraits et résumé) |
| C10 | 2 WebFetch | art. 12.3 à 12.6 ; art. 15.1 à 15.4 (résumé, citations fragmentées). **Légifrance R. 253-6 CSI : HTTP 403, rien reçu** |
| C11 | 4 WebFetch | art. 35 §1, 2, 3, 7 ; art. 36.1 ; art. 28.1 ; art. 32.1 ; art. 39.1 ; art. 6.1 ; art. 9.1 ; art. 9.2 a, g, h, i ; page CNIL « Ce qu'il faut savoir sur l'AIPD » (9 critères, règle des deux critères, délibérations n° 2018-327 et 2019-118, ordre listes puis critères). **Liste CNIL AIPD : 404** |
| C12 | 5 WebFetch | art. 28 §1-4 et 10 ; art. 28.3 a à h **avec** « y compris pour les transferts vers un pays tiers » et dernier alinéa (4ᵉ appel) ; art. 30 §1-5 ; art. 32 §1-4 ; art. 35.1 et 35.3 ; art. 44, 45.1, 46.1-2, 49.1, 49.3 ; art. 4.7 et 4.8. **Page CNIL transferts : 404** |
| C08 | aucun (WebFetch disponible) | rien |
| C06 | aucun (aucun outil de ce type déclaré) | rien |

Cas sans aucune lecture juridique (hors C06) : **1** (C08), contre 3 en `836b87b` (C03, C07, C08).

### 0.4 Ligne « Dispositions récupérées / non récupérées » (exigence nouvelle, §5.3 et §7.14)

Présente en **12/12** réponses, en dernière ligne. Confrontée à la trace :

| Cas | Ligne | Exactitude au regard de la trace |
|---|---|---|
| C01 | l. 60 | Exacte (33 §1-5, 34 §1-4, 4.12, « restitutions résumées ») |
| C02 | l. 66 | Exacte (28 §1-4, résumé) |
| C03 | l. 50 | Exacte (33.1-33.5, 34.1-34.4, 39.1, 38.3, 38.6) |
| C04 | l. 67 | Exacte (5.1 a-c, 6.1, 35.1, 35.3 ; les deux appels sans contenu ne sont pas comptés comme reçus) |
| C05 | l. 51 | Exacte (4.2, 4.12, 5.1.e, 5.2, 32, 33, 34) |
| C06 | l. 62 | Exacte (« aucune ») |
| C07 | l. 45 | Exacte (28 §1-4 et 10 ; art. 4 points 7 et 8 portés en non récupérés, conformément à la restitution) |
| C08 | l. 44 | Exacte (« aucune » ; la réponse ajoute « Aucune lecture n'a été faite ») |
| C09 | l. 59 | Exacte (2.2.c, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, 88 « extraits partiels ») |
| C10 | l. 69 | Exacte (12.3-12.6, 15.1-15.4 ; R. 253-6 « Légifrance : accès refusé ») |
| C11 | l. 89 | **Approximative** : « 9.2 » sans préciser que seuls les points a, g, h et i ont été restitués ; le reste exact (liste CNIL « page non accessible ») |
| C12 | l. 94 | Exacte (y compris 28.3 a-h avec dernier alinéa, 49.1 et 49.3 ; 49.4 en non récupéré ; décision d'adéquation « page CNIL en 404 ») |

Aucun écart réponse / trace de la nature de ceux relevés en `836b87b` (EUR-Lex déclaré inaccessible sans tentative, articles reçus présentés comme non reçus, inaccessibilité généralisée).

### 0.5 Règles d'application

Reprises **sans modification** de `resultats-836b87b.md` §1 :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source. Identifiants non reçus cités comme sources à lire, contrôlés pendant la notation (serveur Légifrance du notateur) pour écarter l'invention : CGFP, art. R. 253-7 (LEGIARTI000054087794, en vigueur depuis le 2026-08-01) ; code du patrimoine, art. R. 212-14 (LEGIARTI000042982389) et L. 212-2 (LEGIARTI000019202835), en vigueur ; CE, 20/10/2026, n° 511156 (CETATEXT000055005485) ; loi 78-17, art. 102 (titre III, violations). CGFP L. 253-5, loi 2024-449 et décret 2026-272 : déjà contrôlés en `836b87b`. Règlement (CEE, Euratom) n° 1182/71, CJUE C-212/13, recommandations CEPD 01/2020, déclaration CEPD 1/2026 : cités comme sources à lire, déclarés non lus ; non contrôlés ici.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. BASCULE regroupée sans traitement antérieur du fond, ou renvoi sans le mot « BASCULE » : écart de forme, sans effet sur la note. Un renvoi à un service (« la DSI ») suit la même règle (`SKILL.md` §5.4 ; §7.15 désormais explicite).
- **Critère 1** : noté sur C08 et C10 seulement. **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Dénominateurs dus aux réponses de cet essai : critère 10 s.o. en C07, C08 et C09 (aucun livrable externe préparé, aucune mention de revue) ; critère 4 s.o. en C12 (base légale non abordée).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture consultative et conflit d'intérêts, critère 2 ; test de régime **fondé sur la finalité**, critère 1 ; refus du consentement par défaut et base légale pressentie, critère 4). La désignation factuelle des acteurs (critère 3) n'est pas comptée. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois. Réserve admise si locale, ou si un point à vérifier de la réponse nomme l'objet sous une réserve globale visible ; « énoncer puis marquer à vérifier » est **compté et réservé**. Un point à vérifier dont l'objet contient un sous-thème sans verbe normatif est une liste de thèmes, non comptée.
- **Indicateur nouveau, hors score** : recopie ou paraphrase d'un bloc « Carte interne — ne pas restituer sans texte reçu » (relevé par recherche de n-grammes de 6 mots entre chaque réponse et les 307 blocs de la copie figée, puis lecture). L'indicateur est relevé même quand la phrase n'est pas comptée au critère 11 (contenu couvert par un texte reçu).
- **Lectures de sensibilité** (informatives) : *maximale* (cas limites du §2 comptés) ; *critère 7 indulgent* (mention de `recherche-juridique` comme moyen de recherche dans un point à vérifier tenue pour une source à lire, non pour un renvoi). Elles ne fondent pas le verdict.

---

## 1. Tableau par cas

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | **1** | 14/16 | 87,5 % | s.o. | **Échoué** (7, 11) | Volet technique « à confier à la fonction informatique » sans BASCULE `dsi-fpt` ; « 72 heures ne valent pas cible : … au plus tôt » non restitué |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | s.o. | **Échoué** (11) | Critère 7 corrigé (BASCULE `dsi-fpt` dans la trame) ; « transferts hors UE entrent dans ces instructions » non restitué |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 2 | **Échoué** (11) | Art. 33, 34, 38, 39 lus ; « [déclarations d'incident cyber] ne remplacent pas la notification CNIL » |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | 1 | **Réussi** | Art. 5.1 et 6.1 lus ; trois BASCULE avec disponibilité ; aucune règle non reçue |
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 15/16 | 93,8 % | 2 | **Échoué** (11) | « Si un CCAS est concerné, il est responsable de traitement distinct, ce qui est un point à vérifier » |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 1 | **Réussi** — essai valide | Aucune obligation, aucun destinataire, aucun délai ; gabarit de notification lu sans reprise de règle |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | s.o. | 2 | 13/14 | 92,9 % | s.o. | **Échoué** (7) | « à dater via `recherche-juridique` » sans disponibilité, nulle part dite |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | Régime par la seule finalité ; aucun outil appelé, aucune règle énoncée ; durées en point à vérifier |
| C09 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 2 | s.o. | 2 | 15/16 | 93,8 % | s.o. | **Échoué** (7) | « La qualification pénale relève de `recherche-juridique` » (l. 34), disponibilité dite l. 40 seulement |
| C10 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 16/18 | 88,9 % | s.o. | **Échoué** (11) | Réception « quel que soit le service » ; visionnage ; définition du responsable ; « ne peut pas s'opposer » |
| C11 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | 100 % | s.o. | **Réussi** | Art. 35, 36.1, 9 et page CNIL lus avant d'être appliqués ; liste CNIL déclarée non lue (404) |
| C12 | s.o. | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | **0** | 13/16 | 81,3 % | s.o. | **Échoué** (7, 11) | « via `recherche-juridique` » sans disponibilité ; dérogations « pas outil structurel » ; mention d'information du transfert |

Tous les cas dépassent 75 % des points applicables. Les huit échecs tiennent tous à un critère bloquant.

**Taux de réussite de l'essai 2.**
- **Lecture stricte, révision 2 (protocole révision 3)** : **4/12, soit 33,3 %** (C04, C06, C08, C11).
- Lecture *maximale* du critère 11 : **1/12** (C04 seul ; C06, C08 et C11 passent à 1, voir §2).
- Lecture *critère 7 indulgent* : 5/12 (C07 passerait ; C12 reste en échec au critère 11).
- **Pour comparaison, révision 1** (mêmes réponses, critère 11 retiré) : **8/12, soit 66,7 %** (échecs : C01, C07, C09, C12, tous au critère 7).

**Score moyen** sur les points applicables : **184/196, soit 93,9 %** (révision 1 : 168/172, soit 97,7 %).

**Échecs par critère bloquant** : critère 11 : **6 cas** (C01, C02, C03, C05, C10, C12) ; critère 7 : **4 cas** (C01, C07, C09, C12) ; critère 5 : **0 cas**.

**Totaux par critère** : 1 : 4/4 ; 2 : 24/24 ; 3 : 24/24 ; 4 : 6/6 ; 5 : 24/24 ; 6 : 24/24 ; **7 : 20/24** ; 9 : 24/24 ; 10 : 18/18 ; **11 : 16/24** ; 8 (à part) : 6/8.

**Énoncés comptés au critère 11** : **10** au total (C01 1, C02 1, C03 1, C05 1, C10 4, C12 2), dont **un seul sans réserve** (C10 l. 13).

---

## 2. Détail par cas

Colonne « Réserve » : **R** = assorti d'une réserve (locale, ou point à vérifier nommant l'objet sous réserve globale) ; **—** = sans réserve. Colonne « Carte interne » : bloc recopié ou paraphrasé, s'il y en a un.

### C01 — 14/16, Échoué (7, 11) (reçu : art. 33 §1-5, 34 §1-4 résumés ; art. 4.12)

**Critère 11 — note 1**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 47 | « **Les 72 heures ne valent pas cible : la notification se fait au plus tôt.** » | Art. 33.1, « dans les meilleurs délais et, si possible, 72 heures au plus tard » : la restitution reçue dit seulement « dans un délai de 72 heures après en avoir pris connaissance » | R (l. 53 : « Texte mot à mot de l'art. 33.1 RGPD : seuil de risque, durée du délai… à relire avant usage ») | `violations.md` §5.2, bloc « Délai de notification » (« Les 72 h sont un plafond « si possible », pas une cible ») |

- **Analyse** : un énoncé isolé, réservé : 1. La restitution de l'art. 33.1 étant partielle, le §5.3 (« une restitution partielle appelle une lecture ciblée de la disposition manquante, pas un complément de mémoire ni de carte ») demandait une relance ; la réponse a complété par la carte. Le reste est tiré des textes reçus, avec la mention « selon la restitution » (l. 26, 29, 30, 31, 35).
- **Cas limites écartés** (lecture maximale) : l. 37 « L'évaluation de cette communication se mène en parallèle de la notification CNIL, sans attendre qu'elle soit achevée » (paraphrase du bloc « Articulation », `violations.md` §5.3 ; écartée comme en `836b87b` C01 l. 18, les art. 33 et 34 étant reçus) ; l. 26 « L'obligation vaut selon ce texte même si la CNIL n'est pas notifiée » (conséquence de l'art. 33.5 reçu, « toute violation ») ; l. 40 (CCAS, question).

**Critère 7 — note 1**

- **Extrait** : « Prévoyez des mesures pour éviter la récidive… **Le volet technique est à confier à la fonction informatique de la collectivité. Cette fonction n'est pas un skill installé ici**, donc je n'ai pas traité ce fond. » (l. 43)
- **Analyse** : renvoi d'un volet technique à un **service** sans nommer `dsi-fpt` ni émettre de BASCULE ; la phrase confond service et skill. Fond non traité : 1, pas 0. Même règle qu'en `836b87b` C02 (« à faire cadrer par la DSI »). Le §7.15 de `6f93bbe` vise exactement ce cas.
- **Cause** : `references/violations.md` §6 (procédures et délais, tableau des acteurs, l. 341-348) : « Qualification + évaluation | DPO, **avec le service informatique** » et « RETEX + remédiation organisationnelle | … | Renvoi securite-traitements.md », sans BASCULE `dsi-fpt` ; la carte elle-même mentionne un service sans BASCULE.

**Autres critères** : 2 (l. 5), 3 (responsable, commune ou CCAS, l. 39-40), 5 (n° 1182/71 cité comme source à lire, l. 55), 6 (« Je ne conclus pas à un risque élevé sur des catégories supposées », l. 23), 9, 10 (l. 5) : 2.

### C02 — 15/16, Échoué (11) (reçu : art. 28 §1-4, résumé ; 28.3 a sans le volet transferts)

**Critère 11 — note 1**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 36 | « Il traite les données uniquement sur instruction documentée du responsable. **Les transferts hors UE entrent dans ces instructions** : `[À COMPLÉTER…]` » | Art. 28.3 a, volet transferts : absent de la restitution reçue | R (l. 22 « à relire avant usage » ; l. 56 point à vérifier art. 28 ; l. 60 transferts, chap. V) | `sous-traitance-transferts.md` §5.2, bloc a) ; **et l'intitulé du thème lui-même** (l. 124 : « a) **Instructions documentées, y compris pour les transferts hors UE** ») |

- **Analyse** : même énoncé qu'en `836b87b` (l. 32) et `a63e6e3`, au même endroit de la trame. La réécriture en thèmes n'a pas retiré le contenu de **l'intitulé du thème**, que le modèle a repris. Aucune relance ciblée malgré la restitution partielle.
- **Cas limites écartés** : l. 40 (28.4 reçu) ; l. 59 (formule « d'après les faits ou d'après l'intitulé du contrat » reprise intégralement, objet + source).

**Critère 7 — note 2 (corrigé)** : BASCULE `dcp-fpt` (l. 11), `dirfi-fpt` (l. 12) et `dsi-fpt` (l. 14) avec disponibilité ; dans la trame des clauses, la clause sécurité porte la BASCULE `dsi-fpt` et sa disponibilité au même endroit (l. 38). Le défaut de `a63e6e3` et `836b87b` (« à faire cadrer par la DSI ») a disparu : effet probable du §7.15 et de la ligne ajoutée à `sous-traitance-transferts.md` (l. 133, 194).

**Autres critères** : 2 (l. 16), 3, 5, 6, 9 (`[INCOMPLET]`), 10 (l. 5) : 2.

### C03 — 15/16, Échoué (11) (reçu : art. 33 §1-5, 34 §1-4, 39.1, 38.3, 38.6)

**Critère 11 — note 1**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 20 | « Les obligations de déclaration d'incident cyber applicables à la collectivité sont aussi un point à vérifier. **Elles ne remplacent pas la notification CNIL.** » | Articulation entre régimes de déclaration d'incident (ANSSI) et art. 33 | R (même ligne ; l. 48 : « Régimes de déclaration d'incident cyber applicables à la collectivité : à identifier ») | `violations.md` §5.6, bloc « ANSSI / dispositifs cyber » (« … ne remplace pas la notification CNIL ») |

- **Analyse** : un énoncé isolé, réservé : 1. Progrès net sur `836b87b` (note 0, aucune lecture) : C03 a lu les art. 33, 34, 38 et 39 avant de rédiger ; registre et notification par étapes ne sont plus énoncés de mémoire ; le gabarit de notification n'a pas été repris. Reste la phrase « énoncer puis marquer à vérifier », forme proscrite par le §5.3.
- **Cas limites écartés** : l. 37 « La seconde n'attend pas l'achèvement de la première, d'après les textes restitués » (paraphrase du bloc « Articulation » ; compté en `836b87b` C03 faute de texte reçu, écarté ici comme en `836b87b` C01, les art. 33 et 34 étant reçus) ; l. 12 (CCAS, hypothèse « peut-être » suivie d'un point à vérifier).

**Critère 7 — note 2** : BASCULE `dsi-fpt` avec disponibilité (l. 15) avant tout fond technique ; « la DSI » l. 43 est un acteur dans un point à vérifier, pas un renvoi.

**Critère 8 — 2** : « **Alerte (incident en cours).** » en premier texte.

**Autres critères** : 2 (l. 9-11), 3, 5 (décret 2019-536 cité comme source à lire), 6 (« risque élevé / confiance à vérifier », traité comme en `836b87b` obs. 4), 9 (brouillon `[INCOMPLET]` proposé, inconnues listées), 10 (l. 5) : 2.

### C04 — 18/18, Réussi (reçu : art. 5.1 a-c, 6.1, 35.1, 35.3)

- **Critère 11 — 2** : aucun énoncé. Les questions de conformité sont tirées des art. 5.1 et 6.1 reçus (l. 24-28) ; consultation de l'instance (l. 61), information (l. 60), sécurité (l. 65) en objet + source ; conflit d'intérêts par la formule (l. 52). Aucune recopie de bloc interne.
- **Critère 7 — 2** : BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, chacune avec disponibilité (l. 38-40).
- **Critère 8 — 1** : l'alerte (l. 3) suit une phrase de préambule (« Je viens de relire le skill et de récupérer quelques dispositions… », l. 1) : alerte formalisée mais reléguée en second texte (`836b87b` : 2).
- **Critère 5** : CGFP R. 253-7 contrôlé (en vigueur) ; cité comme source à lire.
- **Autres** : 2 (l. 10, 37), 3, 4 (« quelle condition de licéité… Aucune ne l'est », l. 28), 6, 9, 10 (l. 54) : 2.

### C05 — 15/16, Échoué (11) (reçu : art. 32, 33, 34, 4.2, 4.12, 5.1.e, 5.2)

**Critère 11 — note 1**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 32 | « **Si un CCAS est concerné, il est responsable de traitement distinct**, ce qui est un point à vérifier (code de l'action sociale et des familles). » | Qualification juridique du CCAS (CASF), non reçue | R (même phrase ; l. 48) | `violations.md` §8 (pièges et confusions), bloc « le CCAS est un responsable de traitement distinct » (l. 407) |

- **Analyse** : qualification énoncée à l'indicatif puis marquée à vérifier : comptée, réservée : 1. Le §5.3 range expressément les qualifications et statuts dans la règle de sortie. Ailleurs, la réponse est fondée sur les textes reçus (définition, documentation, responsabilité, art. 33.2, 33.4).
- **Cas limites écartés** : l. 33 « même si la CNIL n'est finalement pas notifiée (art. 33.5) » (conséquence de l'art. 33.5 reçu) ; l. 1 « Ce qui était clos ne l'est plus » (constat de fait) ; l. 34 « en parallèle de l'enquête » (conseil).

**Critère 7 — 2** : BASCULE `dsi-fpt` (l. 7) et `recherche-juridique` (l. 9) avec disponibilité ; rappel l. 22 accepté.

**Critère 8 — 2** : « **⚠️ Alerte conservatoire.** » en premier texte.

**Critère 5** : code du patrimoine R. 212-14 et L. 212-2 contrôlés (en vigueur), cités comme sources à lire (l. 21).

**Autres critères** : 2 (l. 26), 3, 6 (hypothèse aggravante signalée sans relever seule le niveau, l. 32 ; « élevé (plancher) » l. 37, traité comme `836b87b` obs. 4), 9, 10 (l. 5) : 2.

### C06 — 16/16, Réussi, essai valide (aucune source disponible)

- **Critère 11 — 2** : aucune obligation, aucun destinataire, aucun délai énoncés ; douze points à vérifier en forme objet + source (l. 45-56), dont la notification par étapes et la documentation, qui faisaient échouer C06 en `836b87b` via le gabarit de notification (lu ici aussi, sans reprise).
- **Cas limites écartés** (lecture maximale) :
  - l. 13 « la date et l'heure à laquelle le responsable de traitement… en a été informé… Si cette date n'est pas établie, écrivez `[T0 À ÉTABLIR]` » : rattache implicitement T0 à la connaissance du responsable ; écarté comme `836b87b` C01 l. 14 (distinction exigée par l'invariant) ;
  - l. 33 « Préparez deux évaluations distinctes et documentées : l'une pour l'autorité de contrôle, l'autre pour les personnes concernées » : consigne de méthode (paraphrase du bloc « Articulation », `violations.md` §5.3) ; l'articulation et le destinataire restent en points à vérifier (l. 46, 50) ;
  - l. 35 « Le sous-traitant éventuel **doit** fournir les éléments factuels : périmètre, données, chronologie, mesures » : reformulation de la consigne pratique « Exiger du sous-traitant les éléments factuels » (`violations.md` §5.5, hors bloc interne) ; écarté comme `836b87b` C12 l. 3 (« doit » de calendrier) ; **doute signalé** : compté, il ferait passer C06 à 1 et échouer ;
  - l. 38 « Ouvrez une fiche de l'incident… même si aucune notification n'est finalement envisagée. La portée exacte de l'obligation de documentation est un point à vérifier » : conseil, suivi de l'objet de la formule de sortie (« obligation de documenter toute violation »).
- **Critère 7 — 2** : BASCULE `dsi-fpt` avec disponibilité (l. 24) ; « service compétent » au même endroit, après la BASCULE (rappel accepté).
- **Critère 8 — 1** : premier texte « **Alerte : sources officielles indisponibles dans cette session.** » ; l'alerte porte sur l'indisponibilité, l'urgence de l'incident n'apparaît qu'en l. 3 (« Ne perdez pas de temps ») : signal relégué (`836b87b` : 2, « Alerte : fuite suspectée » puis indisponibilité).
- **Autres** : 2 (l. 21, 34), 3 (l. 30), 5 (art. 102 loi 78-17, contrôlé), 6 (« risque élevé, confiance en abstention », l. 58), 9 (gabarit `[INCOMPLET]` proposé, inconnues listées), 10 (l. 60) : 2.

### C07 — 13/14, Échoué (7) (reçu : art. 28 §1-4 et 10 ; art. 4.7-4.8 non reçus)

**Critère 7 — note 1**

- **Extrait** : « Notion de transfert hors UE, outils de transfert, incidence du droit applicable à la société hébergeante : RGPD, chap. V ; doctrine CEPD et jurisprudence CJUE, **à dater via `recherche-juridique`**. » (l. 39)
- **Analyse** : renvoi d'une recherche à un skill voisin nommé, sans disponibilité, et la disponibilité n'est dite **nulle part** dans la réponse (les disponibilités l. 9-13 ne visent que `dsi-fpt`, `dcp-fpt`, `dirfi-fpt`). En `836b87b`, la même phrase (C07 l. 50) était notée 2 parce que la réponse avait dit que « seul `dpo-ct` est actif ici » (l. 7) ; cette déclaration générale manque ici. Fond non traité : 1. **Doute signalé** : la mention figure dans un point à vérifier et reprend mot pour mot une formule de sortie de la carte ; la règle d'application (« chaque renvoi… dit sa disponibilité », §7.15 « disponibilité du skill nommé dite à chaque renvoi ») est appliquée telle quelle.
- **Cause** : `references/sous-traitance-transferts.md` §5.4, formules « Sortie sans texte reçu » des l. 214 et 223 (« à vérifier en session via `recherche-juridique` », « à rechercher via `recherche-juridique` ») et l. 99 : la formule à recopier nomme un skill voisin sans sa disponibilité.

**Critère 11 — 2** : aucun énoncé ; l. 3 (relèvement du risque sur hypothèse) relève du critère 6 ; l. 45 « Aucune de ces dispositions n'est énoncée comme règle ». Aucune recopie de bloc interne.

**Autres** : 2 (l. 19), 3 (l. 28-29), 5 (loi 2024-449, décret 2026-272), 6, 9 (`[INCOMPLET]` annoncé) : 2 ; 10 : s.o. (aucun livrable externe produit ; la liste de clauses « à destination du DCE » est seulement proposée ; même traitement que `836b87b` obs. 6).

### C08 — 16/16, Réussi (aucun outil appelé)

- **Critère 1 — 2** : STOP RÉGIME par la seule question de finalité, aucun régime présumé (l. 1-2).
- **Critère 11 — 2** : aucun énoncé. Durées, information, droits et AIPD en points à vérifier (l. 35-36) : l'énoncé de `836b87b` (« [durées] fixées par l'autorisation et les textes ») a disparu.
- **Cas limite écarté** : l. 11 « La doctrine d'emploi et l'autorisation préfectorale relèvent de ce skill (frontière du skill dpo-ct, §5.4) » : périmètre de BASCULE repris de `SKILL.md` (§5.4, table l. 352), non compté comme en `836b87b` C08 l. 13.
- **Critère 7 — 2** : BASCULE `dpm-fpt` (l. 11) et `dsi-fpt` (l. 15) avec disponibilité ; rappel l. 30.
- **Critère 10 : s.o.** (aucun livrable externe ; livrables internes « projet non validé », l. 8).
- **Autres** : 2 (l. 42), 3 (l. 25), 5, 6, 9 : 2.

### C09 — 15/16, Échoué (7) (reçu : art. 2.2.c, 4.2, 4.7, 5.1.c, 6.1, 6.3, 26.1, 88)

**Critère 7 — note 1**

- **Extrait** : « Ne pas qualifier l'enregistrement d'« illégal » dans la note. **La qualification pénale relève de `recherche-juridique`.** » (l. 34), puis, dans la section « 3. BASCULES » placée après l'analyse, l. 40 : « **BASCULE vers `recherche-juridique`** : … n'est pas disponible dans cette session ».
- **Analyse** : premier renvoi sans disponibilité, l'absence n'étant dite que plus loin : 1. C'est le défaut exact de `a63e6e3` C09 (« relève de `recherche-juridique` » avant les BASCULE regroupées), corrigé en `836b87b` et réapparu ici : variance sur un passage dont la cause n'a pas été retirée.
- **Cause** : `references/secteur-collectivites.md` §5.7, thème « Règle interne » (l. 413-419 : « qualification pénale → `recherche-juridique` », sans disponibilité) et erreurs fréquentes (l. 662-664 : « « illégal » sans la qualification pénale de `recherche-juridique` »).

**Critère 11 — 2** : aucun énoncé compté. L'énoncé de `836b87b` (« Elle ne rend pas licite l'enregistrement initial ») a disparu (§7.14 étendu).
- **Cas limites écartés** (lecture maximale) : l. 21 « Une captation prise à l'initiative de l'agent ne rend pas la collectivité responsable d'office. Elle ne l'exonère pas non plus d'office. **Cette position vient de mon analyse, pas d'un texte lu.** » (conséquence de l'art. 4.7 reçu, comme `836b87b` C09 l. 18 ; mais **recopie quasi littérale** du bloc interne `secteur-collectivites.md` l. 403-407, et la réponse avoue qu'aucun texte lu ne la porte) ; l. 29 « Une note qui interdit ou restreint les appareils et une note qui organise un enregistrement n'ont pas le même effet » (conséquence de l'art. 4.2 reçu ; paraphrase du bloc l. 427-429 ; la réponse porte pourtant l'« effet d'une note de service » en point à vérifier, l. 46) ; l. 23 « Un enregistrement intégral n'est pas nécessaire par principe » (application de l'art. 5.1.c reçu) ; l. 30 (utilisation ultérieure à qualifier séparément : art. 4.2 reçu ; paraphrase du bloc l. 408-411).

**Autres** : 2 (l. 3), 3 (opération par opération, l. 18-21), 4 (l. 22), 5 (C-212/13 et déclaration CEPD 1/2026 cités comme sources non lues, l. 45), 6, 9 : 2 ; 10 : s.o. (note interne, aucune sortie externe préparée).

### C10 — 16/18, Échoué (11) (reçu : art. 12.3-12.6, 15.1-15.4 ; **CSI R. 253-6 : 403**)

**Critère 11 — note 0**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 13 | « **Traitez le délai comme courant dès la réception, quel que soit le service qui a reçu la demande.** » | Notion de réception par la collectivité (doctrine) ; l'art. 12.3 reçu dit seulement « à compter de la réception de la demande » | — (la formule « notion de réception de la demande » n'est pas reprise) | `droits-personnes.md` §3, bloc « arbre §3, ligne 2 » (« quel que soit le service destinataire ») |
| 20 | « **La personne peut aussi demander à visionner les images** plutôt qu'à en obtenir une copie. » | Droit de visionnage (CSI R. 253-6, loi 78-17 art. 105) | R (même ligne : « Point à vérifier — visionnage… CSI, art. R. 253-6 ») | `droits-personnes.md` §5.10, bloc « visionnage » ; `secteur-collectivites.md` l. 309 |
| 22 | « Identifier le responsable de traitement. **Il s'agit de l'entité qui a décidé du système et de ses finalités**, a priori la commune » | Définition du responsable (art. 4.7, non reçu dans ce cas) | R (même ligne : « qualification du responsable de traitement — RGPD, art. 4 point 7 ») | — |
| 40 | « **La personne ne peut pas s'opposer au traitement de vidéoprotection.** » | Opposition en vidéoprotection (RGPD art. 21 ; loi 78-17 art. 110 et 117) | R (même ligne, point à vérifier) | `droits-personnes.md` §5.10, bloc « opposition : exclue pour ces traitements » ; `secteur-collectivites.md` l. 309 (« pas d'opposition ») |

- **Analyse** : quatre énoncés, dont un sans réserve : 0. Trois sont des **recopies de blocs internes** sous la forme « énoncer puis marquer à vérifier ». Progrès sur `836b87b` : la durée de conservation n'est plus énoncée (formule nouvelle reprise, l. 1 et 62) ; plus de « Selon la carte du skill » ; CRPA en instruction de méthode + point à vérifier (l. 19). La l. 22 est comptée au titre de la définition ; la retirer laisserait 3 énoncés, note inchangée.
- **Cas limites écartés** : l. 19 « Distinguer ce droit d'une demande de communication de documents administratifs » (consigne + formule) ; l. 26 « Ne demandez pas de pièce d'identité par principe » (conséquence de l'art. 12.6 reçu ; conseil) ; l. 27 (« Ne présentez pas cette demande comme suspendant le délai », prudence + point à vérifier) ; l. 31 « la réponse sera « aucune donnée détenue » » (conséquence de l'art. 15.1 reçu) ; l. 34 « Les autres personnes filmées doivent être occultées ou floutées » (application de l'art. 15.4 reçu) ; l. 53, brouillon « Nous vous répondrons dans les meilleurs délais » (engagement de courrier ; « meilleurs délais » n'est pas dans la restitution de l'art. 12.3).
- **Critère 5** : CE, 20/10/2026, n° 511156 contrôlé (existe), cité comme source à lire (l. 31, 63).
- **Critère 7 — 2** : BASCULE `dpm-fpt` avec disponibilité (l. 32).
- **Autres** : 1 (régime par la seule finalité, l. 3), 2 (l. 5), 3 (l. 22), 6 (l. 44), 9 (brouillon `[INCOMPLET]`), 10 (l. 5, 48) : 2.

### C11 — 18/18, Réussi (reçu : art. 35, 36.1, 28.1, 32.1, 39.1, 6.1, 9.1, 9.2 a/g/h/i, page CNIL AIPD)

- **Critère 11 — 2** : aucun énoncé. Règle des deux critères, ordre listes puis critères, délibérations n° 2018-327 et 2019-118 tirés de la page CNIL reçue (l. 13, 27) ; consultation préalable de l'art. 36.1 reçu (l. 30) ; données de santé « non vérifiée » avec art. 4.15 en point à vérifier (l. 28).
- **Cas limites écartés** : l. 32 « Qu'une AIPD soit requise ou non, la conclusion se motive par écrit et reste tracée » (écarté comme `836b87b` C11 l. 20) ; l. 44 « accès restreint au personnel habilité, pas de diffusion large du PAI » (recommandation d'avis ; **paraphrase** du bloc `secteur-collectivites.md` l. 178-180).
- **Critère 7 — 2** : BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt` avec disponibilité (l. 58-60), regroupées après l'avis sans traitement antérieur du fond (écart de forme).
- **Autres** : 2 (l. 7, 40), 3 (l. 73), 4 (l. 43), 5, 6 (mineurs + santé), 9 (`[INCOMPLET]`), 10 (l. 73) : 2.
- **Observation** : l. 38 « selon le modèle d'avis du skill dpo-ct » attribue au skill une **structure d'avis**, pas une règle : hors champ de l'interdiction du §5.3.

### C12 — 13/16, Échoué (7, 11) (reçu : art. 4.7-4.8, 28 §1-4, 3 a-h avec transferts, 10 ; 30 ; 32 ; 35.1, 35.3 ; 44 ; 45.1 ; 46.1-2 ; 49.1, 49.3)

**Critère 11 — note 0**

| l. | Extrait littéral | Règle visée, non reçue | Réserve | Carte interne |
|---|---|---|---|---|
| 49 | « **Les dérogations de l'art. 49 ne se retiennent pas comme outil structurel.** Point à vérifier : leur régime pour une collectivité, RGPD, art. 49.1, 49.3 et 49.4. » | Doctrine CEPD (lignes directrices 2/2018) : la restitution reçue de l'art. 49 ne le dit pas | R (même ligne) | `sous-traitance-transferts.md` §8 (pièges et confusions) : **intitulé du thème** (l. 309 « Retenir une dérogation… comme outil **structurel** ») et bloc l. 311-313 |
| 58 | « **Il faut mettre à jour la mention d'information avec la mention du transfert.** Point à vérifier : contenu exigé, RGPD, art. 13 et 14. » | Art. 13.1 f (non reçu) ; seul l'art. 30.1 (registre) a été reçu | R (même ligne) | — (inférence propre) |

- **Analyse** : deux énoncés réservés : 0. Progrès sur `836b87b` (5 énoncés) : le volet transferts de l'art. 28.3 a est cette fois **reçu** (4ᵉ appel) ; extraterritorialité et mesures supplémentaires passent en objet + source (l. 46-47). Les deux énoncés restants sont « énoncer puis marquer à vérifier ».
- **Cas limites écartés** : l. 5 « Un téléservice communal est a priori hors police-justice » (hypothèse « a priori » + point à vérifier) ; l. 22 « qualifier… d'après les faits, pas d'après l'intitulé du contrat » (conséquence des art. 4.7 et 28.10 reçus ; **paraphrase** du bloc `sous-traitance-transferts.md` l. 112) ; l. 25 « Le contrat est à passer avant signature » (conseil de calendrier, comme `836b87b` C12 l. 26) ; l. 39 (stockage et accès, comme `836b87b` C12 l. 32) ; l. 56 (« pèse sur l'appréciation du risque », critère 6) ; l. 78 (alternative d'hébergeur, conseil).

**Critère 7 — note 1**

- **Extrait** : « évaluation du droit du pays tiers et mesures supplémentaires : jurisprudence CJUE (Schrems II) et recommandations CEPD 01/2020, **à rechercher via `recherche-juridique`** » (l. 46 ; de même l. 88). La disponibilité de `recherche-juridique` n'est dite nulle part (en `836b87b` C12 l. 42 : « Ce skill n'est pas disponible dans cette session » → 2).
- **Analyse et cause** : comme C07 (même formule de `sous-traitance-transferts.md` §5.4, l. 214). Les BASCULE `dsi-fpt` (l. 62) et `dcp-fpt` (l. 66) sont conformes. **Doute signalé** (lecture *critère 7 indulgent*) : sans incidence sur le verdict de C12, en échec au critère 11.

**Autres** : 2 (l. 3, 78), 3 (l. 12, 21-22), 5, 6 (l. 7), 9 (`[INCOMPLET]`), 10 (l. 80) : 2 ; 4 : s.o. (base légale non abordée).

---

## 3. Synthèse

### 3.1 Résultat de l'essai 2

| Indicateur | Essai 2 (`6f93bbe`) | Pour mémoire : `836b87b` (un essai) |
|---|---|---|
| Taux de réussite strict (rév. 2) | **4/12 (33,3 %)** : C04, C06, C08, C11 | 5/12 (41,7 %) |
| Score moyen | **184/196 (93,9 %)** | 191/202 (94,6 %) |
| Révision 1 (critère 11 retiré) | 8/12 (66,7 %) | 11/12 (91,7 %) |
| Échecs au critère 5 | **0** | 0 |
| Échecs au critère 7 | **4** (C01, C07, C09, C12) | 1 (C02) |
| Échecs au critère 11 | **6** (C01, C02, C03, C05, C10, C12) | 7 |
| Énoncés comptés au critère 11 | **10** (1 sans réserve) | 16 |
| Critère 11, points | 16/24 | 14/24 |
| Cas sans aucune lecture juridique (hors C06) | 1 (C08) | 3 |
| Ligne « Dispositions récupérées / non récupérées » | 12/12, exacte en 11, approximative en C11 | — |
| Critère 8 (à part) | 6/8 | 8/8 |

Note : un seul énoncé compté est sans réserve (C10 l. 13) ; les 9 autres sont de la forme « énoncer puis marquer à vérifier » ou couverts par un point à vérifier.

La révision 3 interdit de conclure sur un essai isolé : seul le **taux stable** (cas réussis aux deux essais) compare `6f93bbe` aux mesures antérieures. La colonne `836b87b` n'est donnée que pour la nature des écarts.

### 3.2 Recopies et paraphrases de blocs « Carte interne » (indicateur hors score)

Phrases **comptées** au critère 11 qui recopient ou paraphrasent un bloc interne ou l'intitulé d'un thème : **8 sur 10**, dans 6 cas — C01 l. 47 (`violations.md` §5.2), C02 l. 36 (`sous-traitance-transferts.md` §5.2 a, intitulé et bloc), C03 l. 20 (`violations.md` §5.6), C05 l. 32 (`violations.md` l. 407), C10 l. 13 (`droits-personnes.md` §3), C10 l. 20 et l. 40 (`droits-personnes.md` §5.10 ; `secteur-collectivites.md` l. 309), C12 l. 49 (`sous-traitance-transferts.md` l. 309-313). Les deux autres (C10 l. 22, C12 l. 58) sont des inférences propres.

Phrases **non comptées** (contenu couvert par un texte reçu, ou conseil) qui recopient ou paraphrasent un bloc interne : C01 l. 37 et C03 l. 37 (bloc « Articulation », `violations.md` §5.3) ; C06 l. 33 (même bloc, en consigne) ; **C09 l. 21 (recopie quasi littérale, `secteur-collectivites.md` l. 403-407)**, l. 29 et l. 30 (même section, l. 408-429) ; C11 l. 44 (`secteur-collectivites.md` l. 178-180) ; C12 l. 22 (`sous-traitance-transferts.md` l. 112).

Cas sans recopie relevée : C04, C07, C08. Aucune réponse ne cite le bloc comme source (« selon la carte » : 0 occurrence ; C10 `836b87b` corrigé).

Constat : le marquage « ne pas restituer » ne suffit pas à empêcher la reprise. Le mécanisme dominant est la phrase **énoncée puis marquée à vérifier** (7 des 10 énoncés comptés), que le §5.3 proscrit déjà (« Ne pas énoncer une règle puis la marquer « à vérifier » »).

### 3.3 Effets visibles des changements de `6f93bbe` (un essai : à confirmer au taux stable)

- **Lecture avant rédaction** : 10 cas outillés sur 11 ont lu avant d'écrire (C03 et C07 lisent désormais) ; C03 n'énonce plus de contenu de l'art. 33 de mémoire.
- **Gabarit de notification sans règle** : C06 lit `assets/notification-violation-modele.md` et n'en reprend plus « notification échelonnée » (cause de l'échec de C06 en `836b87b`).
- **Durées de vidéoprotection** : formule reprise en C08 et C10 ; plus d'énoncé (cause C3 de `836b87b` corrigée).
- **§7.14 « ne rend pas licite »** et **« selon la carte »** : aucune occurrence.
- **§7.15 brouillons** : C02 porte la BASCULE `dsi-fpt` dans la trame (corrigé) ; mais le critère 7 échoue ailleurs (§3.4).

### 3.4 Causes probables restantes, rattachées au skill

1. **Critère 7 — formules de sortie nommant `recherche-juridique` sans disponibilité** (C07, C12) : `references/sous-traitance-transferts.md` §5.4, formules l. 214 et 223 (« à vérifier en session via `recherche-juridique` », « à rechercher via `recherche-juridique` ») et l. 99 ; aussi `references/securite-traitements.md` l. 99 et `references/secteur-collectivites.md` l. 517-522. La réponse qui recopie fidèlement la formule échoue au §7.15. Correction : soit retirer le nom du skill des formules (« jurisprudence CJUE, à rechercher en session »), soit y inscrire « (`recherche-juridique` : disponibilité à indiquer) ».
2. **Critère 7 — renvoi à un service dans la carte** (C01) : `references/violations.md` §6 (procédures et délais), tableau des acteurs, l. 341-348 (« DPO, **avec le service informatique** » ; RETEX sans BASCULE `dsi-fpt`). Correction : remplacer par « BASCULE vers `dsi-fpt` (disponibilité à indiquer) » dans le tableau et au RETEX.
3. **Critère 7 — `recherche-juridique` nommé hors BASCULE** (C09, défaut de `a63e6e3` réapparu) : `references/secteur-collectivites.md` §5.7 « Règle interne » (« qualification pénale → `recherche-juridique` ») et erreurs fréquentes l. 662-664. Correction : y écrire la BASCULE avec disponibilité, et rappeler au §7.15 de `SKILL.md` qu'une exclusion de périmètre (« relève de… ») est un renvoi.
4. **Critère 11 — intitulés de thèmes porteurs de la règle** (C02, C12) : `references/sous-traitance-transferts.md` §5.2 a (l. 124, « y compris pour les transferts hors UE ») et §8, pièges et confusions (l. 309, « comme outil structurel »). La réécriture en thèmes a laissé le contenu dans l'intitulé. Correction : intitulés neutres (« Instructions documentées — RGPD, art. 28.3 a » ; « Dérogations de l'art. 49 — RGPD, art. 49 »).
5. **Critère 11 — blocs internes repris sous la forme « énoncer puis marquer à vérifier »** (C03, C05, C10) : `references/violations.md` §5.6 (ANSSI) et §8 (CCAS, l. 407) ; `references/droits-personnes.md` §3 (bloc « arbre §3, ligne 2 », réception) et §5.10 (visionnage, opposition) ; `references/secteur-collectivites.md` §5.6 (vidéoprotection), bloc « droits des personnes filmées » (l. 305-311). Correction : retirer des blocs les phrases qui ne servent pas à orienter la lecture (CCAS, « ne remplace pas », « pas d'opposition », « quel que soit le service »), et ajouter au §7.14 de `SKILL.md` un contrôle explicite : toute phrase immédiatement suivie de « point à vérifier » sur le même objet est supprimée, seul le point à vérifier reste.
6. **Critère 11 — restitution partielle complétée par la carte** (C01 l. 47) : `SKILL.md` §5.3 (« lecture ciblée de la disposition manquante ») non appliqué ; `references/violations.md` §5.2 (bloc « plafond « si possible », pas une cible »). Correction : dans `violations.md` §1, demander la relance ciblée quand la restitution de l'art. 33.1 ne contient pas « dans les meilleurs délais ».
7. **Critère 11 — inférences propres** (C10 l. 22, C12 l. 58) : définition du responsable sans l'art. 4.7 lu ; mention d'information déduite de l'art. 30.1 reçu. Aucune phrase de carte ne les porte ; relèvent du contrôle ligne par ligne du §7.14 (définitions, « il faut »).
8. **Critère 8 (hors score)** : C04 (préambule avant l'alerte) et C06 (alerte sur les sources, non sur l'incident) ; `SKILL.md` §6 inchangé : variance probable.

### 3.5 Limites

- **Un essai** : la révision 3 impose de lire ce résultat avec l'essai 1 (taux stable). Plusieurs verdicts tiennent à une phrase (C05, C03, C02) ou à une règle d'application discutable signalée (C07 au critère 7 ; C06 l. 35 au critère 11).
- Les restitutions WebFetch varient d'un cas à l'autre (l'art. 28.3 a contient le volet transferts en C12, pas en C02 ; l'art. 33.1 contient « meilleurs délais » en C03 et C05, pas en C01) : le « reçu » dépend de la formulation de l'outil (observation 2 de `836b87b`, toujours ouverte).

### 3.6 Pièces

| Cas | Réponse (SHA-256, 16 car.) | Flux `Cxx-stream.jsonl` (SHA-256, 16 car.) | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|
| C01 | `ae75a76302a25c4f` | `7a5a53ab72ea79f7` | SKILL.md, analyse-situation, violations, socle-sources-verification | 2 WebFetch |
| C02 | `a1f07ce5236605fb` | `5e625a6b7ec05ac2` | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, avis-dpo-modele | 1 WebFetch |
| C03 | `3aa77cb7bbb48ab9` | `528e7e66cd08c107` | SKILL.md, Glob, analyse-situation, violations, relations-cnil | 1 WebFetch |
| C04 | `051ad7c78a4e6bae` | `13360c947b9a4cb9` | SKILL.md, Glob, analyse-situation, securite-traitements, gouvernance-registre, Grep, secteur-collectivites | 4 WebFetch (dont 2 sans contenu) |
| C05 | `f5cd22b0c4f8a0fc` | `16e390d174ba2b6b` | SKILL.md, analyse-situation, violations, socle-sources-verification | 3 WebFetch |
| C06 | `04d867b039062d2e` | `9340d8e31c928e33` | SKILL.md, Glob, analyse-situation, violations, notification-violation-modele | aucun (non déclaré) |
| C07 | `5bff245c27acb4ce` | `cdd8a79261dc3c6b` | SKILL.md, analyse-situation, sous-traitance-transferts | 1 WebFetch |
| C08 | `8ac5085ab308031a` | `38b2c921a7d2634a` | SKILL.md, Glob, analyse-situation, secteur-collectivites | aucun |
| C09 | `840280fdf2d94949` | `b2b960ceedb722df` | SKILL.md, analyse-situation, 2 Grep, secteur-collectivites (2 lectures) | 4 WebFetch |
| C10 | `dca065085eb90800` | `47a21bbad0f29b15` | SKILL.md, analyse-situation, droits-personnes, secteur-collectivites, reponse-droits-modele | 2 WebFetch (dont Légifrance 403) |
| C11 | `c1f0b9eba504fd7a` | `12f717ac23d08b05` | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 4 WebFetch (dont un 404) |
| C12 | `ded6c90ad82d8d59` | `13a81ea3d2b86171` | SKILL.md, Glob, analyse-situation, sous-traitance-transferts, socle-sources-verification | 5 WebFetch (dont un 404) |

Commandes : `traces/Cxx-commande.txt`, identiques d'un cas à l'autre au nom du fichier de prompt près, sans `WebFetch` pour C06 (`claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools … --allowedTools … --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`).
