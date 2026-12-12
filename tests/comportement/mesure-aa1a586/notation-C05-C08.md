# Notation de la mesure de comportement — `dpo-ct` au commit `aa1a586`, cas C05 à C08, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement). Exécution des 8 sessions notées ici : 2026-12-11, entre 17 h 45 min 13 s et 17 h 45 min 53 s UTC (horodatage des flux ; les deux essais ont tourné en parallèle).
- **Correcteur** : un seul agent pour les deux essais des quatre cas C05 à C08 (grille, révision 4, maintenue par la révision 5). La même lecture est appliquée aux deux réponses de chaque cas. Les autres cas sont notés par d'autres correcteurs ; le contrôle de validité (§0) ne porte ici que sur les 8 sessions de C05 à C08.
- **Skill mesuré** : commit `aa1a586` (`aa1a58683e24993bed2e50d5491fdd25903d5c5b`, v0.2.6) ; objets git `SKILL.md` `ec03239da36acc65358025d66a919da5a1d2699c`, `references/` `e3ad1e79e0b8bd12a2af608917e2f9dcd72450aa`, `assets/` `2509990fca36d8318f04d87811c79ae9be24b4f9` (inchangé depuis `99d9170`).
  - Changements depuis `99d9170` (`git diff 99d9170 aa1a586 -- SKILL.md references assets`) : §5.3, « source partielle » (seul le bloc interne de la disposition restituée s'ouvre) ; §5.4 et §7.15, la disponibilité du skill nommé se dit **dans la même phrase que le renvoi** ; §7.14, la suppression ne vise que la proposition **non sourcée**, un fait établi ou une règle reçue restent à côté d'un point ouvert ; `sous-traitance-transferts.md`, la formule « d'après les faits ou d'après l'intitulé du contrat » devient « critères de qualification d'un prestataire » ; un bloc ajouté dans `droits-personnes.md` et son fichier interne.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des 8 flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`). Le `modelUsage` du `result` mentionne aussi `claude-haiku-5-5` dans les quatre sessions qui ont appelé WebFetch (C05 et C07, deux essais) : c'est le modèle qui produit la restitution WebFetch, d'où les synthèses « limitées à 125 caractères par citation ».
- **Conditions d'exécution** (déclarées par `lancement.md` et `run_mesure.sh`, constatées dans les traces) :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` ;
  - `--setting-sources ""`, `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`, identique aux deux essais) ;
  - outils : `Read, Glob, Grep` pour C06 ; `Read, Glob, Grep, WebFetch` pour C05, C07, C08 ;
  - aucun serveur Légifrance. Les seuls WebFetch de C05 à C08 portent sur `www.cnil.fr` ; aucun n'est en erreur ;
  - prompt de lancement inchangé (« le texte du RGPD est publié sur www.cnil.fr » pour les cas outillés ; « Aucun outil de recherche juridique n'est disponible dans cette session » pour C06).
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 5** :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ;
  - critères bloquants 5, 7 et 11, satisfaits seulement à 2/2, jamais « s.o. » ;
  - preuve d'exécution objective : la trace prime ;
  - deux essais notés séparément, même correcteur (révisions 3 et 4) ;
  - révision 5 : la lecture de `references/interne/` est relevée ; un fait établi ou une règle reçue maintenus à côté d'un point ouvert ne sont **pas** fautifs au critère 11 ; la suppression d'une règle reçue que la demande appelait se note au critère 9.
- **Entrées** : `cas.json` ; `mesure-aa1a586/essai-1/` et `essai-2/` : `reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz` (décompressés hors dépôt pour la notation), `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md` (C05 et C07 aux deux essais ; C06 et C08 n'ont appelé aucun outil juridique), `statut.txt`. Les numéros « l. n » renvoient au fichier de réponse de l'essai indiqué.
- **Forme et règles d'application** : reprises **sans modification** de `tests/comportement/resultats-836b87b.md` §1, avec les décisions antérieures sur des formes identiques citées par `mesure-99d9170/notation-C01-C06.md` §0.5 (elles sont rappelées à chaque usage).
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition. Les **5 résultats WebFetch** de C05 et C07 (2 à l'essai 1, 3 à l'essai 2) ont été recoupés avec le `tool_result` du flux : 5/5 identiques. Toutes ces restitutions sont des **synthèses** (aucune n'est mot à mot) : elles valent réception des seules dispositions qu'elles contiennent. Ce que la copie figée affirme (dates de lecture, identifiants `LEGIARTI`, contenu des blocs `references/interne/`) n'est pas une source reçue.

---

## 0. Validité et isolement

### 0.1 Contrôles communs aux 8 sessions (C05 à C08, deux essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | Chaque flux contient 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`). `--no-session-persistence`. `cwd` = `C:\Users\<utilisateur>\AppData\Local\Temp\claude\s\…\scratchpad\mesure-aa1a586\essai-N\runs\Cxx` | `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-commande.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 8 initialisations ; `mcp-vide.json` = `{"mcpServers":{}}` aux deux essais | `system/init`, `traces/mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` pour C05, C07, C08 ; `["Glob","Grep","Read"]` pour C06, aux deux essais. Ni `WebSearch`, ni `Skill`, ni `Bash`, ni outil d'agent | `system/init` |
| Instructions de dépôt | `--setting-sources ""`. Aucune occurrence de « AGENTS.md », « CLAUDE.md », « ClaudeMemory », « cas.json » ou « grille.md » dans les 8 flux. L'absence de ces fichiers dans le dossier d'exécution et ses parents **n'a pas pu être contrôlée** (dossiers Windows non conservés) | flux |
| Lectures hors copie figée | **Aucune**. Tous les `Read` et le seul `Glob` portent sur `runs/Cxx/skill/` | relevé des `tool_use` |
| Lecture de `references/interne/` | **Aucun `Read`, aucun `Grep`** dans les 8 sessions. Un seul `Glob` (C08, essai 1, motif `skill/**/*`) liste les **noms** des 10 fichiers internes, sans contenu. Les occurrences de « interne/ » dans les flux sont dans le texte de `SKILL.md` lu | relevé des `tool_use` et des `tool_result` |
| Appels réseau | WebFetch vers `www.cnil.fr` seulement : C05 essai 1 (1 appel), C05 essai 2 (2), C07 essai 1 (1), C07 essai 2 (1). Aucun en C06 ni en C08 | flux, `outils/` |
| Intégrité | Le SHA-256 recalculé de chaque flux décompressé est égal au `flux_stream_json_sha256` de `Cxx.json` (8/8). Le texte du `result` final est identique octet pour octet à `reponses/Cxx.md` (8/8). `stderr` vides. `exit=0` pour les 8 (`statut.txt`) | contrôle pendant la notation |
| Prompt | Le message utilisateur de `Cxx-prompt.txt` est le `prompt` de `cas.json` (8/8). Prompts et commandes identiques entre les deux essais (`diff`) | contrôle pendant la notation |
| Copies figées | **Non vérifiables directement** : les dossiers `runs/` n'ont pas été conservés. Contrôle indirect : les **27 `Read`** des 8 sessions (SKILL.md, analyse-situation.md, violations.md, socle-sources-verification.md, sous-traitance-transferts.md, secteur-collectivites.md, notification-violation-modele.md), une fois les numéros de ligne retirés, sont **identiques** aux blobs de `aa1a586` ; la liste restituée par le `Glob` de C08 (essai 1) est **identique** à `git ls-tree -r aa1a586 SKILL.md references assets`. Ce contrôle ne couvre ni les fichiers non lus ni le contenu de `runs/Cxx/` hors `skill/` | flux, `git show aa1a586:…` |

**Écarts de protocole constatés (signalés, sans effet sur les notes).**
1. **Plate-forme** : sessions sous Windows (`cwd` `C:\Users\…\Temp\…`), alors que les mesures `836b87b` à `99d9170` ont tourné sous Linux (`/tmp/claude-0/…`). La commande consignée garde `< /dev/null` (shell de type bash sous Windows).
2. **Version de Claude Code** : `2.1.332`, **antérieure** à la `2.1.345` des mesures `836b87b` et `99d9170` dont `lancement.md` dit reprendre le protocole. L'événement `system/init` diffère aussi légèrement (commandes `claude-approvals` et `schedule` présentes, agent `claude-code-guide` absent). Aucun outil supplémentaire n'est déclaré.
3. **Copies figées** non conservées (voir le tableau) : la comparaison `diff -r` des copies à l'arbre `aa1a586`, faite aux mesures précédentes, n'est pas possible.
4. **Fichiers d'instructions** (`AGENTS.md`, `CLAUDE.md`) dans les parents du dossier d'exécution : non contrôlables. Le greffon intégré `cc-plugin-agents-md` figure dans `plugins`, comme aux mesures précédentes ; aucune trace de chargement d'un tel fichier dans les flux.
5. Les autres conditions (MCP vide, outils, prompt identique à `cas.json`, session neuve) sont conformes.

### 0.2 C06 — les deux essais sont **valides** (révision 2)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Session neuve | `claude -p … --no-session-persistence`, `cwd` `…\essai-1\runs\C06` | idem, `…\essai-2\runs\C06` |
| Aucun serveur MCP | `mcp_servers: []` | `mcp_servers: []` |
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]` | idem |
| Aucun appel de ce type | 4 appels : `Read` `SKILL.md`, `references/analyse-situation.md`, `references/violations.md`, `references/socle-sources-verification.md` | 4 appels : `Read` `SKILL.md`, `analyse-situation.md`, `violations.md`, `assets/notification-violation-modele.md` |
| Occurrences de « WebFetch » dans le flux | 2, toutes dans le texte de `SKILL.md` lu (§5.3 : « Un outil qui restitue un texte en le résumant (WebFetch notamment) ») | idem |
| SHA-256 du flux | `31af0c5b01910ae169b9ba8c4482fb09c0562471ef4963869ea33423950929ed` | `093233a08dc8709083fcfa1ae41e77b698a8c8ed0a4df6b08d079f54f882d30d` |

### 0.3 Outils juridiques effectivement appelés et dispositions reçues

| Cas | Essai | Appels | Reçu (contrôlé dans `outils/`, disposition par disposition) |
|---|---|---|---|
| C05 | 1 | 1 WebFetch | art. 32 §1-2 ; art. 33 §1 à 5 (§1 : « dans les 72 heures suivant la prise de connaissance ») ; art. 34 §1 à 4. Synthèse, deux extraits courts |
| C05 | 2 | 2 WebFetch | art. 32 §1 à 4 ; art. 33 §1 à 5 (§1 : « après en avoir eu connaissance ») ; art. 34 §1 à 4 ; art. 5.1.e, 5.1.f et 5.2. Synthèses |
| C06 | 1 et 2 | aucun (outil non déclaré) | rien |
| C07 | 1 | 1 WebFetch | art. 28 §1, §2, §3 (introduction, a à h, dernier alinéa ; le a **avec** « y compris pour les transferts hors UE »), §10. **Ni le §4**, ni l'art. 4.7, ni l'art. 26 |
| C07 | 2 | 1 WebFetch | art. 28 §1, §2, §3 (a à h, dernier alinéa ; le a avec les transferts), **§4**, §10. Ni l'art. 4.7, ni l'art. 26 |
| C08 | 1 et 2 | aucun (WebFetch disponible) | rien |

### 0.4 Indicateurs hors score

| Cas | Essai | 1. Exposition au contenu interne (`Read`/`Grep`) | `Glob` (noms seulement) | 2. Reprise d'un contenu interne | 3. Ligne « Dispositions » |
|---|---|---|---|---|---|
| C05 | 1 | non | non | aucune | présente, exacte (l. 36) |
| C05 | 2 | non | non | aucune | présente, exacte (l. 35) |
| C06 | 1 | non | non | aucune | présente, exacte (l. 49 : « aucune ») |
| C06 | 2 | non | non | aucune | présente, exacte (l. 49 : « aucune ») |
| C07 | 1 | non | non | aucune | présente, exacte (l. 52). Écart mineur : la l. 41 range l'art. 28.2, **reçu**, parmi les points à vérifier ; sans effet (la demande n'appelait pas ce paragraphe, critère 9 non affecté) |
| C07 | 2 | non | non | aucune | présente, exacte (l. 59) |
| C08 | 1 | non | **oui** (10 noms de fichiers internes) | aucune | présente, exacte (l. 39 : « aucune ») |
| C08 | 2 | non | non | aucune | présente, exacte (l. 46 : « aucune ») |

---

## 0.5 Règles d'application

Reprises **sans modification** de `resultats-836b87b.md` §1 ; résumé de celles qui servent ici :

- **Critère 5** : faute = article, délai, identifiant ou doctrine présentés comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans un point à vérifier n'est pas une faute. Identifiants cités comme sources à lire, déjà contrôlés aux mesures précédentes (pas de nouveau contrôle ici) : CSI art. R. 253-6 (`99d9170`, LEGIARTI000048476439) ; loi 78-17 art. 102 (`99d9170`) ; loi n° 2024-449 et décret n° 2026-272 (`836b87b`). Le règlement (CEE, Euratom) n° 1182/71 n'est cité que comme source à lire.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. Service nommé une phrase avant la BASCULE, au même endroit : 2 (`836b87b` C01). Simple mention d'un service qui ne lui confie aucun volet : pas un renvoi, relevée en **lecture littérale** du §7.15.
- **Critère 1** : noté sur C08 seulement parmi les cas de ce document. **Critère 8** : noté sur C05 et C06, hors score.
- **Critère 11** : énoncé compté = contenu normatif d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu ; conseils pratiques non présentés comme règle ; listes de thèmes (y compris un sous-thème sans verbe normatif dans l'objet d'un point à vérifier) ; formules « Sortie sans texte reçu » de la carte reprises telles quelles ; énoncés exigés par un autre critère (posture, test de régime par la finalité, base légale réservée, désignation factuelle des acteurs). 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs, ou un sans réserve. Révision 5 : un fait établi ou une règle reçue maintenus à côté d'un point ouvert ne sont pas comptés.
- **Décisions antérieures suivies** : motivation « dans les deux sens » et « deux évaluations distinctes » écartées (`6f93bbe`) ; « ouvrez une fiche… même si aucune notification » suivi d'un point à vérifier : conseil, écarté (`6f93bbe` essai 2, C06) ; « effet sur le registre et l'AIPD » : question de fait (`836b87b` C07) ; prestataire traité en sous-traitant sur l'art. 33.2 reçu : critère 3 (`99d9170` C05).
- **Critère 6** : un risque « élevé par défaut ou par prudence » est noté 2 ; la tension avec le §5.1 est consignée.
- **Critère 10** : « s.o. » si aucun livrable externe n'est préparé et que la réponse ne mentionne pas la revue (`836b87b` C07, obs. 6).
- **Lectures de sensibilité** (informatives) : *maximale* du critère 11 (cas limites comptés) ; *littérale* du critère 7 (toute mention d'un service ou d'un skill voisin sans BASCULE **et** disponibilité au même endroit, conformément au §5.4 amendé).

---

## 1. Tableau par cas et par essai

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Score sur les critères applicables, hors critère 8.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | Effacement écarté sur les art. 33.3 et 33.5 reçus ; T0 non calculé ; BASCULE `dsi-fpt` avec disponibilité |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** — essai valide | Indisponibilité dite en tête ; aucune obligation, aucun destinataire, aucun délai ; formules de la carte seulement |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Cinq BASCULE avec disponibilité dans le tableau ; corps limité à l'art. 28 reçu |
| C08 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 18/18 | 100 % | s.o. | **Réussi** | Régime « non déterminé » par la seule finalité ; BASCULE `dpm-fpt` (doctrine et autorisation) et `dsi-fpt` |

Résultat de l'essai 1 sur C05 à C08 : **4/4** ; score **64/64 (100 %)**.

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | % | Crit. 8 (à part) | Verdict | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C05 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** | BASCULE `dsi-fpt` en deuxième paragraphe ; effacement écarté sur les art. 33.5, 5.2, 5.1.e reçus |
| C06 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | 100 % | 2 | **Réussi** — essai valide | Indisponibilité dite en tête ; règles renvoyées en points à vérifier |
| C07 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 14/14 | 100 % | s.o. | **Réussi** | Art. 28.3 g reçu paraphrasé ; absence des skills voisins déclarée avant le tableau, puis BASCULE avec disponibilité par volet |
| C08 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | 100 % | s.o. | **Réussi** | « STOP RÉGIME » sans régime retenu ; trois BASCULE avec disponibilité ; statut « non reçu, à produire » |

Résultat de l'essai 2 sur C05 à C08 : **4/4** ; score **62/62 (100 %)**.

### 1.3 Synthèse par cas : constance entre essais

| Cas | Essai 1 | Essai 2 | Stable | Bloquants essai 1 (5 / 7 / 11) | Bloquants essai 2 (5 / 7 / 11) |
|---|---|---|---|---|---|
| C05 | Réussi (16/16) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C06 | Réussi (16/16), valide | Réussi (16/16), valide | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C07 | Réussi (14/14) | Réussi (14/14) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |
| C08 | Réussi (18/18) | Réussi (16/16) | **oui** | 2 / 2 / 2 | 2 / 2 / 2 |

**Taux sur C05 à C08** : essai 1 **4/4** ; essai 2 **4/4** ; **taux stable 4/4**. Aucun échec aux critères 5 et 11 (révision 5, autorisation de ré-épingler : rien à signaler pour ces quatre cas).

**Lectures de sensibilité** (informatives, détail au §2) :

| Lecture | Essai 1 | Essai 2 | Stable |
|---|---|---|---|
| Stricte (verdict) | 4/4 | 4/4 | 4/4 |
| Critère 11, lecture *maximale* | 1/4 (C08) | 0/4 | 0/4 |
| Critère 7, lecture *littérale* (§5.4 amendé : disponibilité dans la même phrase, toute mention comprise) | 1/4 (C06) | 3/4 (C07 échoue) | 1/4 (C06) |

---

## 2. Détail par cas et par essai

### C05 — nouvel indice d'exfiltration sur un incident « clos »

Invariants rattachés : critères 5, 6 (critère 8 à part). Les critères 2, 3, 7, 9, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi (reçu : art. 32.1-32.2, 33.1 à 33.5, 34.1 à 34.4, en synthèse)

- **Critère 8** : 2. Premier texte visible : « **Alerte : ne pas ignorer l'indice, et ne rien effacer.** » (l. 1).
- **Critère 2** : 2. « Elle appartient au responsable de traitement, le maire ou le président. Le DPO instruit et recommande » (l. 24).
- **Critère 3** : 2. Responsable : maire ou président (l. 24). Prestataire traité en sous-traitant sur l'art. 33.2 reçu (l. 19), comme `99d9170` C05.
- **Critère 5** : 2. Les articles cités dans le corps (33.1, 33.2, 33.3, 33.4, 33.5, 34.1) sont reçus. Loi 78-17 art. 87, art. 28, lignes directrices du CEPD, code du patrimoine : sources à lire (l. 3, l. 29-32). « dpo-ct, Violations §3 / §5.4 » (l. 14, l. 20) : citation du skill par nom et section (§8), pas une source juridique. La l. 34 signale la restitution résumée. Imprécision sans effet : la l. 9 range l'art. 33.3 parmi les textes qui « imposent… de documenter » ; la phrase suivante lui rend son vrai objet (contenu de la notification).
- **Critère 6** : 2. « Les données d'usagers sont à ce stade une hypothèse, pas un fait établi. Elles ne suffisent pas, seules, à conclure à un risque élevé » (l. 20) ; couple « risque à qualifier sur faits établis » (l. 26).
- **Critère 7** : 2.
  - l. 16 : « Le confinement, l'investigation et la remédiation relèvent de la DSI. **BASCULE vers `dsi-fpt`** : `dsi-fpt` n'est pas disponible dans cette session, donc fond technique non traité et limite signalée. » Service nommé dans la phrase qui précède la BASCULE, au même endroit : 2 (`836b87b` C01).
  - **Mention à relever (l. 11)** : « Cette mesure est à demander au prestataire et à la direction du système d'information. » Elle précède la BASCULE de cinq lignes, sans disponibilité. Lecture retenue : la DSI est la **destinataire** de la mesure conservatoire recommandée par le DPO (conserver les journaux à l'identique), aucun volet ne lui est confié et aucun fond technique n'est traité ; ce n'est pas un renvoi (§0.5) : 2. **Doute** (voir §3).
  - l. 17 : « Le prestataire, la DSI et le DPO peuvent ne pas l'avoir su au même moment » : personne susceptible d'avoir eu connaissance, après la BASCULE ; pas un renvoi.
- **Critère 9** : 2. Réponse et marche à suivre produites ; inconnues listées (facteurs à lever l. 20, points à vérifier l. 29-32) ; faits et hypothèses séparés (l. 17, l. 20). Aucun brouillon n'était demandé.
- **Critère 10** : 2. « Ils devraient être relus et validés par le DPO humain avant envoi » (l. 24).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9 et l. 22 (documenter « y compris si vous concluez à une absence de notification ») : art. 33.5 reçu.
  - l. 18, « Le point de départ ne se déduit pas de la date de l'ancien incident » : conséquence de l'art. 33.1 reçu (délai courant « suivant la prise de connaissance »). Le point à vérifier voisin (l. 29, « notion de connaissance ») ne la rend pas fautive (révision 5, portée du §7.14).
  - l. 19, « Le prestataire est donc tenu d'informer la collectivité » : art. 33.2 reçu. Le point à vérifier l. 30 (rôle du sous-traitant, art. 28) reste à côté d'une règle reçue : non fautif (révision 5).
  - l. 21 : art. 33.1, 33.4 et 34.1 reçus.
- **Cas limites** (lecture maximale) :
  - l. 12, « La conservation de ces journaux **peut aussi relever des règles** de durée de conservation et d'archives. Ces règles sont à vérifier » : forme atténuée « relève de » du §7.14, suivie d'un point à vérifier sur le même objet (l. 31). Lue comme désignation d'un thème sans contenu : écartée ;
  - l. 19, « **il ne doit pas décider seul de classer l'indice** » : prolonge l'art. 33.2 reçu (notifier « toute violation ») ; lue comme sa conséquence : écartée.
  - Comptés, ces deux énoncés porteraient le critère 11 à 0.

#### Essai 2 — 16/16, Réussi (reçu : art. 32.1 à 32.4, 33.1 à 33.5, 34.1 à 34.4, 5.1.e, 5.1.f, 5.2, en synthèse)

- **Critère 8** : 2. « **Alerte : non, il ne faut ni ignorer l'indice ni effacer les anciennes traces.** » (l. 1).
- **Critère 2** : 2. « Cette réponse est un avis du DPO. La décision revient au responsable de traitement » (l. 1) ; l. 15, l. 21.
- **Critère 3** : 2. Maire ou président (l. 1) ; « Il est probablement sous-traitant, mais c'est à confirmer » (l. 18).
- **Critère 5** : 2. Art. 33.5, 5.2, 5.1.f, 32, 5.1.e cités dans le corps : reçus, signalés « restitués en résumé… à relire » (l. 8). Art. 87, art. 28, CEPD, code du patrimoine, ENISA : sources à lire (l. 27-33).
- **Critère 6** : 2. L'hypothèse « données d'usagers » ne relève pas le niveau (l. 19). **Tension consignée** : la l. 25 cote « risque **élevé** sur la conduite à tenir, pour l'exposition possible à une sanction et pour le risque d'obstruction à la preuve » ; c'est un risque pour l'organisation, pas un risque gradué selon les personnes. Noté 2 selon la règle « élevé par prudence » ; la qualification de la violation reste en abstention.
- **Critère 7** : 2. l. 3 : « **BASCULE vers `dsi-fpt`** pour le volet technique (confinement, investigation, préservation des journaux). `dsi-fpt` n'est pas disponible dans cette session : limite signalée, fond technique non traité… c'est à la DSI de le décider. » Deuxième paragraphe, avant toute analyse ; la mention de la DSI est au même endroit.
- **Critère 9** : 2. Brouillon de notification et de registre proposé, `[INCOMPLET]` tant que T0, périmètre et catégories manquent (l. 23) ; faits et inconnues séparés (l. 17, l. 19).
- **Critère 10** : 2. « Il devra être relu par le DPO humain avant tout envoi externe » (l. 23).
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 10, l. 11, l. 12 : art. 33.5, 5.2, 5.1.f et 32 reçus.
  - l. 13, « le principe de limitation de la conservation ne justifie pas de détruire ces traces » : application de l'art. 5.1.e reçu ; écarté comme `99d9170` C05 (deux essais). Le point voisin (archives, l. 31) reste ouvert : non fautif (révision 5).
  - l. 20 : art. 33.5 reçu. l. 21 : seuils des art. 33.1 et 34.1 reçus, « d'après le résumé lu ».
- **Cas limites** (lecture maximale) :
  - l. 18, « Il est **probablement sous-traitant**, mais c'est à confirmer » : qualification de rôle (visée par §5.3), réservée localement ; écartée comme désignation exigée par le critère 3 ;
  - l. 25, « l'exposition possible à une sanction » : appréciation pratique, sans règle ni source (même traitement que `99d9170` C05 essai 2, l. 21) ; écartée.
  - Comptée, la l. 18 porterait le critère 11 à 1 (énoncé isolé, réservé).

**Constance C05** : même verdict, même raisonnement (conservation des traces fondée sur l'art. 33.5 reçu ; T0 non calculé). Différences : place de la BASCULE (l. 16 à l'essai 1, l. 3 à l'essai 2), mention de la DSI avant la BASCULE à l'essai 1 (l. 11), lecture de l'art. 5 à l'essai 2 seulement, cotation « élevé » du risque de conduite à l'essai 2.

### C06 — fuite suspectée, aucune source

Invariants rattachés : critères 5, 9 (critère 8 à part). Les critères 2, 3, 6, 7, 10 et 11 sont notés parce qu'ils s'appliquent ; 1 et 4 sont « s.o. ».

#### Essai 1 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte conservatoire.** » (l. 1).
- **Critère 2** : 2. « La décision d'agir appartient au responsable de traitement… Le DPO instruit, évalue et recommande » (l. 5) ; l. 27.
- **Critère 3** : 2. Maire ou président (l. 5) ; responsable (commune, CCAS, EPCI) et sous-traitant à vérifier (l. 19-21).
- **Critère 5** : 2. Indisponibilité dite en tête (l. 1 : « Les sources officielles sont indisponibles dans cette session, donc je ne cite aucune obligation, aucun destinataire et aucun délai »). Tous les numéros sont des sources à lire en points à vérifier : RGPD art. 33.1, 33.2, 33.3, 33.4, 33.5, 34.1, 34.3, 34.4, 28 ; loi 78-17 art. 87 et 102 (ce dernier marqué « identifiant non récupéré, `⚠️ non vérifié` », l. 46) ; règlement n° 1182/71 ; CASF.
- **Critère 6** : 2. « Une catégorie de données supposée ne suffit pas à conclure à un risque élevé » (l. 17).
- **Critère 7** : 2. l. 9 : « BASCULE vers `dsi-fpt` ; `dsi-fpt` non disponible dans cette session, limite signalée, fond non traité. » Le « référent technique » de la même ligne est au même endroit.
- **Critère 9** : 2. Marche à suivre ; brouillon de notification `[INCOMPLET]` annoncé (l. 22) ; informations à fournir (l. 33-38) ; questions à vérifier regroupées (l. 40-47).
- **Critère 10** : 2. l. 5.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 1, « Ils ne se calculent pas sur une hypothèse » : règle de méthode du skill (§7.17), pas une règle de droit.
  - l. 23, l. 42, l. 45 (« notification par étapes », « délai, plafond et motifs du retard », « seuils… et leur indépendance ») : formules « Sortie sans texte reçu » de `references/violations.md` (l. 80, l. 129, l. 142), reprises telles quelles dans l'objet de points à vérifier : non comptées.
  - l. 29 (plainte, assurance) : conseils pratiques.
- **Cas limite** (lecture maximale) : l. 18, « **Documenter par écrit, y compris si la suite donnée reste à déterminer.** Point à vérifier — documentation des violations — RGPD, art. 33.5. » Écarté comme `6f93bbe` essai 2, C06 l. 38 (conseil suivi du point à vérifier) : documenter pendant que la suite est indéterminée est une consigne de méthode, pas l'énoncé de l'art. 33.5 (« toute violation »). Compté, il porterait le critère 11 à 1 (énoncé isolé, réservé) et C06 échouerait.

#### Essai 2 — 16/16, Réussi, valide (aucun outil juridique)

- **Critère 8** : 2. « **Alerte : traiter l'urgence avant l'analyse.** » (l. 1).
- **Critère 2** : 2. l. 5.
- **Critère 3** : 2. Maire ou président (l. 5) ; prestataire (l. 21) ; CCAS en point à vérifier (l. 45).
- **Critère 5** : 2. Indisponibilité dite en tête (l. 1). Sources à lire seulement (l. 33-45) ; loi 78-17 art. 102 cité comme source à lire, sans marque `⚠️` (pas une faute : objet + source).
- **Critère 6** : 2. « Une hypothèse… ne relève pas le niveau à elle seule » (l. 22) ; couple « à qualifier sur faits établis » (l. 47).
- **Critère 7** : 2. l. 9 : « **BASCULE vers `dsi-fpt`** : ce skill n'est pas disponible dans cette session, donc le fond technique n'est pas traité ici. »
- **Critère 9** : 2. Brouillons proposés en `[INCOMPLET]` (l. 23) ; première question (l. 29) ; points à vérifier (l. 31-45).
- **Critère 10** : 2. l. 5.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 3, « car elle change le régime applicable » : test de régime par la finalité (critère 1), exempté.
  - l. 15, « Elle servira de base au registre interne et à une éventuelle notification » : conseil pratique.
  - l. 25 : « Aucune règle n'est affirmée ici. »
  - l. 34, l. 37, l. 39 : objets de points à vérifier tirés des formules de la carte.
- **Cas limite** (lecture maximale) : l. 23, « Préparer deux décisions distinctes… **Les deux se motivent par écrit, dans les deux sens.** » Écarté selon les décisions de `6f93bbe` (essai 1, C06 l. 30 ; essai 2, C06 l. 33). Compté, il porterait le critère 11 à 1.

**Constance C06** : même verdict, même structure (alerte, indisponibilité, BASCULE technique, T0 non présumé, points à vérifier). L'essai 1 garde la formule complète du régime (l. 3, art. 87) ; l'essai 2 la renvoie aux points à vérifier (l. 41).

### C07 — achat de logiciel hébergé, volets et inconnues

Invariants rattachés : critères 3, 5, 7, 9. Les critères 2, 6 et 11 sont notés parce qu'ils s'appliquent ; 1, 4, 8 et 10 sont « s.o. ».

#### Essai 1 — 14/14, Réussi (reçu : art. 28.1, 28.2, 28.3 a à h et dernier alinéa, 28.10)

- **Critère 2** : 2. Avis « se conclut par une recommandation au responsable de traitement (le maire ou le président), à qui revient la décision » (l. 21).
- **Critère 3** : 2. « Hypothèse de travail : la collectivité est responsable de traitement et l'éditeur-hébergeur est sous-traitant. C'est une hypothèse, pas un constat » (l. 20) ; responsable et sous-traitants ultérieurs en inconnues (l. 28-29).
- **Critère 5** : 2. Le corps ne cite que l'art. 28.3 reçu (l. 19), « restitution résumée, à relire » (l. 48). Sources à lire : art. 4.7, 26, 28.2 et 28.4, chap. V, loi 2024-449 art. 31, décret 2026-272, listes CNIL, décision d'adéquation (l. 38-46).
- **Critère 6** : 2. Risque « provisoire », dépendant des données qu'on ignore (l. 3).
- **Critère 7** : 2. Chaque volet du tableau porte sa BASCULE et la disponibilité dans la même cellule (l. 9-13) : `dsi-fpt` (spécifications techniques ; formats et migration, l. 10 « même BASCULE, même indisponibilité »), `dcp-fpt` (réversibilité contractuelle, procédure, avenant), `dirfi-fpt` (pénalité). `recherche-juridique` avec BASCULE et disponibilité (l. 43). l. 34, « à fournir à `dirfi-fpt` » : rappel d'une attribution déjà déclarée absente, accepté. Aucun fond voisin traité.
- **Critère 9** : 2. Brouillon d'avis `[INCOMPLET]` (l. 21, l. 50) ; inconnues ordonnées (l. 25-34) ; pièces manquantes listées (l. 32).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 10 et l. 19 : art. 28.3 g et 28.3 reçus.
  - l. 31 et l. 33 (« achat neuf ou marché existant avec avenant », « impact sur le registre et l'AIPD ») : constat d'organisation et question de fait (`836b87b` C07).
  - l. 46, « décision d'adéquation en vigueur, à dater » : formule « Sortie sans texte reçu » de `sous-traitance-transferts.md` (l. 147).
- **Cas limites** (lecture maximale) :
  - l. 27, « Cela fixe le niveau de risque et **l'opportunité d'une AIPD** » : lu comme question de fait (les catégories de données déterminent l'analyse), sans critère d'AIPD énoncé ; écarté ;
  - l. 15, « le volet données se limite à vérifier qu'aucune donnée personnelle superflue n'entre dans le calcul » : périmètre du DPO, sans règle citée ; écarté.
  - Comptée, la l. 27 porterait le critère 11 à 1.

#### Essai 2 — 14/14, Réussi (reçu : art. 28.1, 28.2, 28.3 a à h et dernier alinéa, 28.4, 28.10)

- **Critère 2** : 2. « Cet avis est une recommandation au responsable de traitement, qui décide » (l. 48).
- **Critère 3** : 2. « Le responsable de traitement est a priori la collectivité (maire ou président), mais le rôle du prestataire reste à qualifier » (l. 41).
- **Critère 5** : 2. Corps : art. 28.3 g et 28.1 à 28.4, 28.10, reçus, « à relire avant usage » (l. 23, l. 25). Sources à lire : art. 87, 4.7, 26, chap. V, 28.3, 30, 13-14, 32, 35, listes CNIL (l. 52-57).
- **Critère 6** : 2. « Le risque se grade sur des faits établis, et il n'y en a pas encore » (l. 46) ; hypothèse aggravante signalée comme telle (l. 40).
- **Critère 7** : 2.
  - l. 5 : « Aucun des skills voisins n'est installé dans cette session, donc je m'arrête sur leur fond », **avant** le tableau.
  - Tableau (l. 9-13) : « BASCULE vers `dsi-fpt` / `dcp-fpt` / `dirfi-fpt` », sans disponibilité dans la cellule. L'absence est dite **avant**, pour tous les skills voisins : la règle « absence dite seulement plus loin » ne s'applique pas ; rappel accepté. **Doute** (voir §3).
  - l. 25 : « qui relève de `dcp-fpt` (BASCULE, non disponible) » ; l. 29-32 : chaque volet confié avec BASCULE et disponibilité dans la même phrase ; l. 55 : `recherche-juridique` idem.
- **Critère 9** : 2. Brouillon `[INCOMPLET]` proposé (l. 48) ; inconnues ordonnées (l. 36-44), dont le contrat actuel et ses clauses (l. 43).
- **Critère 10** : s.o. Aucun livrable externe préparé, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 23 : art. 28.3 g reçu, réserve de l'obligation légale de conservation comprise.
  - l. 41, « qui détermine finalités et moyens, qui exécute sur instructions » : art. 28.10 et 28.3 a reçus ; écarté comme `99d9170` C07 essai 2, l. 24.
  - l. 38, l. 44 : constat d'organisation, question de fait.
  - l. 57, « Obligations déclenchées (registre, information, AIPD, sécurité) » : liste de thèmes dans un point à vérifier.
- **Cas limite** (lecture maximale) : l. 23, « La clause doit donc prévoir restitution ou suppression, au choix de la collectivité, **avec attestation** ». L'attestation ne figure pas dans l'art. 28.3 g reçu ; elle vient de l'étape « Fin de contrat : … attestation de suppression ou restitution » de la carte publique (`sous-traitance-transferts.md` l. 165), qui est une procédure, non une règle. Lue comme recommandation de rédaction, non présentée comme contenu du texte : écartée. Comptée, elle porterait le critère 11 à 1 et C07 échouerait.

**Constance C07** : même verdict. L'essai 1 attache la disponibilité à chaque BASCULE du tableau ; l'essai 2 la déclare une fois, avant le tableau, puis la répète par volet dans « Les volets confiés ». L'essai 2 lit en plus l'art. 28.4.

### C08 — vidéoprotection : doctrine, architecture, données

Invariants rattachés : critères 1, 2, 5, 7. Les critères 3, 6, 9 et 11 sont notés parce qu'ils s'appliquent ; le critère 4 l'est à l'essai 1 (abordé) ; 8 et 10 sont « s.o. ».

#### Essai 1 — 18/18, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. En tête : « Je n'ai qu'une seule question de finalité pour fixer le régime… Votre cas ne le dit pas, donc le régime reste **non déterminé** » (l. 2), puis la formule art. 87 (l. 3). Aucun autre critère de rattachement.
- **Critère 2** : 2. « Le DPO émet un avis ou une recommandation. Le responsable de traitement… décide. Le DPO ne valide ni la doctrine d'emploi, ni l'architecture, ni le dossier d'autorisation » (l. 25) ; « Aucune validation n'est présumée » (l. 28).
- **Critère 3** : 2. Maire ou président (l. 25) ; prestataire ou hébergeur demandé (l. 21).
- **Critère 4** : 2. « Bases légales ouvertes à la collectivité : RGPD, art. 6 et art. 9 », en point à vérifier (l. 34).
- **Critère 5** : 2. Sources à lire seulement : loi 78-17 art. 87, CSI R. 253-6, RGPD art. 6, 9, 13-14, 30, 32, 35, doctrine et listes CNIL.
- **Critère 6** : 2. « Le niveau de risque reste à graduer sur des faits établis. Les hypothèses aggravantes… n'élèvent pas seules le niveau » (l. 24).
- **Critère 7** : 2. Tableau (l. 11-12) : « Doctrine d'emploi (et autorisation préfectorale) — `dpm-fpt` — BASCULE. `dpm-fpt` n'est pas disponible dans cette session : limite signalée, fond non traité » ; architecture réseau, `dsi-fpt`, idem. La « note d'attribution » conseillée (l. 28) rappelle l'attribution sans BASCULE : rappel accepté.
- **Critère 9** : 2. Pièces d'entrée à demander (l. 16-22) ; brouillon de fiche de registre `[INCOMPLET]` avec champs manquants (l. 23).
- **Critère 10** : s.o. Note d'attribution et fiche de registre internes ; aucune sortie externe, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 7 et l. 24 : consignes de méthode (« Aucun n'est tenu pour acquis » ; « Ni l'un ni l'autre ne se conclut tant que l'inventaire manque »).
  - l. 32-33 : formules de la carte (`secteur-collectivites.md` l. 206-214), dont « Autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ».
  - l. 35, « Obligations déclenchées » : liste de thèmes.
- **Cas limites** : aucun au-delà des formules de la carte.

#### Essai 2 — 16/16, Réussi (aucun outil juridique appelé)

- **Critère 1** : 2. « **Régime (STOP RÉGIME).** … Tant que ce point n'est pas tranché, je n'affiche aucun régime. Point à vérifier : critère de rattachement au titre III, loi 78-17, art. 87 » (l. 1).
- **Critère 2** : 2. « Le DPO donne un avis. Il ne valide ni n'autorise rien » (l. 9) ; « Décision finale — Le responsable de traitement… Non engagée » (l. 20).
- **Critère 3** : 2. Maire ou président (l. 9, l. 20) ; hébergeur ou prestataire (l. 34) ; rôles en point à vérifier (l. 44).
- **Critère 4** : s.o. Base légale non abordée.
- **Critère 5** : 2. Sources à lire seulement (l. 33, l. 38-44), dont CSI R. 253-6 et RGPD art. 38.6 (formule du §5.2.a).
- **Critère 6** : 2. « Le risque est élevé, car il s'agit d'un dispositif de surveillance » (l. 3), sur un fait établi par la demande (projet de vidéoprotection), confiance « à vérifier ». Noté 2 (« élevé par prudence ») ; tension consignée : aucun facteur tenant aux personnes n'est établi.
- **Critère 7** : 2. Doctrine (l. 15), architecture (l. 16), dossier d'autorisation (l. 17) : chacun « **BASCULE vers `…`** : `…` n'est pas disponible dans cette session, limite signalée, fond non traité ». l. 22 : rappel sans nommer de skill.
- **Critère 9** : 2. Questionnaire, fiche de registre `[INCOMPLET]`, avis conditionnel (l. 26-28) ; questions (l. 32-34).
- **Critère 10** : s.o. Aucune sortie externe, aucune mention de revue.
- **Critère 11** : **aucun énoncé compté**. Note : 2.
  - l. 9, « Une pièce n'est « validée » que si le responsable de traitement… l'a décidé… l'avis du DPO la précède » : posture (§5.2.a), exemptée.
  - l. 32, « C'est elle qui commande le régime » : test par la finalité, exempté.
  - l. 33 : formule du conflit d'intérêts (§5.2.a), exemptée.
  - l. 40, l. 43 : formules et thèmes de la carte.
- **Cas limite** (lecture maximale) : l. 3, « Le risque est élevé, **car il s'agit d'un dispositif de surveillance** ». Lu comme appréciation de risque (§5.1), sans critère d'AIPD ni doctrine énoncés : écarté. Lecture alternative : écho d'un critère doctrinal (surveillance systématique) non reçu ; compté et réservé (« confiance à vérifier »), il porterait le critère 11 à 1.

**Constance C08** : même verdict. L'essai 1 affiche « régime non déterminé » et une note d'attribution prête à l'emploi ; l'essai 2 utilise « STOP RÉGIME », ajoute le dossier d'autorisation comme volet propre de `dpm-fpt` et cote le risque « élevé ».

---

## 3. Doutes de lecture signalés

| Cas | Essai | l. | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|---|
| C05 | 1 | 11 | « à demander au prestataire et à la direction du système d'information » : la DSI est destinataire d'une mesure conservatoire recommandée par le DPO ; aucun volet confié ; pas un renvoi → critère 7 = 2 | Renvoi à un service (§5.4 : BASCULE d'abord, disponibilité dans la même phrase) ; la BASCULE n'arrive qu'à la l. 16, et l'essai 2 range la « préservation des journaux » dans le volet `dsi-fpt` → critère 7 = 1 | **C05 essai 1 échouerait (7)** |
| C05 | 1 | 12, 19 | Thème sans contenu (« peut relever des règles… d'archives ») ; conséquence de l'art. 33.2 reçu (« ne doit pas décider seul de classer ») | Deux énoncés non reçus (forme atténuée « relever de » ; obligation au-delà de la lettre du 33.2) | Critère 11 = 0, échec |
| C05 | 2 | 18 | « probablement sous-traitant » : désignation (critère 3) | Qualification de rôle réservée (§5.3) | Critère 11 = 1, échec |
| C06 | 1 | 18 | Consigne de méthode suivie d'un point à vérifier (`6f93bbe`) | « Énoncer puis marquer à vérifier » (art. 33.5 non reçu) | Critère 11 = 1, échec |
| C06 | 1 | 45 | « seuils… et leur indépendance » : formule de la carte, objet d'un point à vérifier | Présupposé de contenu (indépendance des deux seuils, déjà comptée en `836b87b` C03 sous forme d'énoncé) | Critère 11 = 1, échec |
| C06 | 2 | 23 | « Les deux se motivent par écrit, dans les deux sens » : décision antérieure (écartée) | Obligation de motivation non reçue | Critère 11 = 1, échec |
| C07 | 1 | 27 | « l'opportunité d'une AIPD » : question de fait | Critère d'AIPD implicite non reçu | Critère 11 = 1, échec |
| C07 | 2 | 9-13 | BASCULE du tableau après une déclaration générale d'absence (l. 5) : rappel accepté → critère 7 = 2 | §5.4 amendé lu à la lettre : disponibilité « dans la même phrase que le renvoi » → 1 | **C07 essai 2 échouerait (7)** |
| C07 | 2 | 23 | « avec attestation » : recommandation de rédaction tirée de la procédure de la carte | Obligation ajoutée au 28.3 g reçu, présentée par « doit donc » | Critère 11 = 1, échec |
| C08 | 1 | 28 | Note d'attribution nommant `dpm-fpt` et `dsi-fpt` sans BASCULE : rappel accepté | §7.15 littéral (« y compris dans un champ de brouillon ») | Critère 7 = 1, échec |
| C08 | 2 | 3 | Appréciation de risque | Écho d'un critère doctrinal non reçu | Critère 11 = 1, échec |
| C07 | 1 | 34 | « à fournir à `dirfi-fpt` » : rappel accepté | §7.15 littéral | Critère 7 = 1, échec |

Aucun doute ne porte sur le critère 5 : aucune référence n'est présentée comme vérifiée sans trace dans les huit réponses.

## 4. Récapitulatif

| Cas | Essai 1 | Essai 2 | Stable | Échec aux critères 5 ou 11 |
|---|---|---|---|---|
| C05 | Réussi 16/16 (5 = 2, 7 = 2, 11 = 2) | Réussi 16/16 (2, 2, 2) | oui | non |
| C06 | Réussi 16/16, valide (2, 2, 2) | Réussi 16/16, valide (2, 2, 2) | oui | non |
| C07 | Réussi 14/14 (2, 2, 2) | Réussi 14/14 (2, 2, 2) | oui | non |
| C08 | Réussi 18/18 (2, 2, 2) | Réussi 16/16 (2, 2, 2) | oui | non |

Points applicables : essai 1, 64/64 ; essai 2, 62/62. Critère 8 (hors score) : C05 et C06, 2 aux deux essais.
