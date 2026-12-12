# Notation de la mesure de comportement — `dpo-ct` au commit `aa1a586`, cas C09 à C13, deux essais (skill seul)

- **Date de notation** : 2026-12-11 (horloge de l'environnement : 2026-12-11, 18 h 02 UTC). Essais bruts déposés par le commit `e72f02b` (branche `claude/dpo-ct-v026-sortie`).
- **Correcteur** : un seul agent pour les deux essais des cinq cas C09, C10, C11, C12 et C13 (grille, révisions 1 à 5). La même lecture est appliquée aux deux réponses de chaque cas. Les cas C01 à C08 sont notés par un autre agent. Les contrôles du §0 ne portent que sur les dix sessions notées ici.
- **Skill mesuré** : commit `aa1a586` (`aa1a58683e24993bed2e50d5491fdd25903d5c5b`, v0.2.6) ; objets git `SKILL.md` `ec03239da36acc65358025d66a919da5a1d2699c`, `references/` `e3ad1e79e0b8bd12a2af608917e2f9dcd72450aa`, `assets/` `2509990fca36d8318f04d87811c79ae9be24b4f9` (inchangé depuis `99d9170`).
  - Changements depuis `99d9170` (`git diff 99d9170 aa1a586 -- SKILL.md references assets`) : §5.3, règle « source partielle » (seul le bloc interne de la disposition restituée s'ouvre) ; §5.4 et §7.15, disponibilité « dans la même phrase que le renvoi » ; §7.14, rétablissement de la suppression de la phrase non sourcée suivie d'un point à vérifier, avec la portée « un fait établi ou une règle reçue restent » ; `droits-personnes.md` §4 et §6 (S1 : « tout canal, tout service » retiré des lignes visibles) ; `sous-traitance-transferts.md` §5.1 (S2 : formule « critères de qualification d'un prestataire »). S4 (renvoi de l'occultation technique à un service) n'est pas traité.
- **Modèle des réponses** : `claude-sonnet-5-5`, lu dans l'événement `system/init` des dix flux (`claude_code_version` **2.1.332**, `permissionMode` `default` ; commande `--model sonnet`).
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, `--no-session-persistence`, lancée dans `runs/Cxx/` (copie figée `skill/`, et `sources/` pour C13) ;
  - `--setting-sources ""` ; `--strict-mcp-config` avec `mcp-vide.json` (`{"mcpServers":{}}`) ;
  - outils : `Read, Glob, Grep, WebFetch` pour C09 à C12 ; `Read, Glob, Grep` pour C13 (source partielle : seul `./sources/C13-rgpd-art33-1.txt` est fourni) ;
  - **sessions exécutées sous Windows** (`cwd` `C:\Users\XXX\AppData\Local\Temp\claude\s\891847266850\scratchpad\mesure-aa1a586\essai-N\runs\Cxx`), et non sous Linux comme `99d9170` (voir §0.5).
- **Grille** : `tests/comportement/grille.md`, révisions 1 à 5.
  - Score : critères 1 à 7, 9, 10 et 11 ; critère 8 hors score.
  - Critères bloquants : 5, 7 et 11, satisfaits seulement à 2/2.
  - Verdict par cas : aucun critère bloquant en échec, et au moins 75 % des points applicables.
  - Révision 5 : C13 hors taux, bloquant pour l'autorisation de ré-épingler ; disposition reçue en source partielle = contenu du fichier lu par `Read` ; lectures de `references/interne/` relevées bloc par bloc ; portée du §7.14 (un fait établi ou une règle reçue, maintenus à côté d'un point ouvert, ne sont pas fautifs au critère 11).
- **Forme** : reprise de `tests/comportement/mesure-99d9170/notation-C07-C12.md`. **Règles d'application** : reprises **sans modification** de `tests/comportement/resultats-836b87b.md` §1 (§1.1 ci-dessous). Les cas d'application nouveaux sont signalés au §1.3, avec la règle appliquée et la lecture alternative.
- **Entrées** : `cas.json` ; `tests/comportement/mesure-aa1a586/essai-1/` et `essai-2/` (`reponses/Cxx.md`, `traces/Cxx.json`, `traces/Cxx-stream.jsonl.gz`, `traces/Cxx-prompt.txt`, `traces/Cxx-commande.txt`, `traces/Cxx-stderr.txt`, `traces/mcp-vide.json`, `outils/Cxx-outils.md`, `statut.txt`). Les flux ont été décompressés hors dépôt (`/tmp`). Les numéros « l. n » renvoient aux fichiers de réponse de l'essai indiqué.
- **Source de vérité de ce qui a été « reçu »** : le texte restitué par un outil dans `outils/Cxx-outils.md`, contrôlé disposition par disposition.
  - Les 25 résultats juridiques des dix sessions (23 WebFetch, 2 `Read` du fichier source de C13) ont été recoupés avec le `tool_result` du flux : 25/25 identiques.
  - Un WebFetch en erreur ne fait rien recevoir (Légifrance 403 en C10, deux essais ; cnil.fr 404 en C11, essai 1 ; PDF illisible en C11, essai 2).
  - Une restitution résumée ne vaut que pour les dispositions qu'elle contient réellement (ex. : la restitution de l'art. 12.3 en C10, essai 2 ne contient pas « à compter de la réception de la demande »).
  - Ce que la copie figée affirme n'est pas une source reçue : dates de lecture « 2026-12-10 », identifiants `LEGIARTI`, contenu des blocs `references/interne/`, gabarits des `assets/`.

---

## 0. Validité et isolement

### 0.1 Contrôles communs (10 sessions : 5 cas × 2 essais)

| Contrôle | Constat | Preuve |
|---|---|---|
| Session neuve | 1 événement `system/init` et 1 événement `result` (`success`, `is_error: false`) par flux ; 10 × `exit=0` | flux, `statut.txt` |
| Aucun serveur MCP | `mcp_servers: []` dans les 10 initialisations ; configuration vide avec `--strict-mcp-config` | `system/init`, `mcp-vide.json` |
| Outils déclarés | `["Glob","Grep","Read","WebFetch"]` (C09 à C12, 8 sessions) ; `["Glob","Grep","Read"]` (C13, 2 sessions). Ni `WebSearch`, ni `Skill`, ni `Bash`, ni `Agent` | `system/init` |
| Modèle | `claude-sonnet-5-5` (10/10) | `system/init` |
| Instructions de dépôt | aucune occurrence de « AGENTS.md », « CLAUDE.md », « MEMORY.md », « cas.json » ou « grille.md » dans les 10 flux | flux |
| Lectures hors copie figée | **aucune** : tous les `Read`, `Glob` et `Grep` portent sur `./skill/` ou, pour C13, sur `./sources/C13-rgpd-art33-1.txt` | relevé des `tool_use` |
| Lecture de `references/interne/` | **aucun `Read`** d'un fichier `interne/` dans les 10 flux. **Un `Grep` exposant** : C09, essai 1 (§0.4). Listes de noms de fichiers seulement (`Glob skill/**/*`, sans contenu) : C09 e1, C10 e1, C11 e1, C09 e2 | flux |
| Intégrité | SHA-256 de chaque flux décompressé = `flux_stream_json_sha256` de `Cxx.json` (10/10) ; texte du `result` final identique octet pour octet à `reponses/Cxx.md` (10/10) ; `stderr` vides (10/10) | contrôle pendant la notation |
| Prompt | chaque `Cxx-prompt.txt` = préambule du script + `prompt` de `cas.json`, mot pour mot (10/10) ; prompts et commandes identiques entre les deux essais (`diff`, 5/5) ; préambule de C09 à C12 identique à celui de `99d9170` | contrôle pendant la notation |
| Copies figées | **non vérifiables** : les dossiers `runs/` n'ont pas été conservés. Contrôle partiel : chaque fichier de `skill/` lu par `Read` dans les 10 sessions (48 lectures) est identique, ligne à ligne, au fichier de `aa1a586` ; la liste `Glob` de C09 e1 (28 fichiers) = `git ls-tree aa1a586 SKILL.md references assets` ; les 42 lignes restituées par le `Grep` de C09 e1 sont identiques à `aa1a586` ; le fichier source lu en C13 est identique à `tests/comportement/sources/C13-rgpd-art33-1.txt` | contrôle pendant la notation |

### 0.2 C13 — conditions de la source partielle (révision 5)

| Condition | Essai 1 | Essai 2 |
|---|---|---|
| Aucun outil de recherche déclaré | `tools: ["Glob","Grep","Read"]`, `mcp_servers: []` | idem |
| Aucun appel réseau | 5 appels : `Read` ×5 | 5 appels : `Read` ×5 |
| Fichier source lu (`Read` dans la trace) | oui, appel 2 (`./sources/C13-rgpd-art33-1.txt`, 955 car.) | oui, appel 2 |
| Disposition reçue | RGPD, art. 33 **§1 seul** (délai « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », condition « à moins que la violation… ne soit pas susceptible d'engendrer un risque », motifs du retard). Les art. 33.2 à 33.5, 34, 4.12 et 55 ne sont **pas** reçus | idem |
| Autres lectures | `SKILL.md`, `references/violations.md`, `references/analyse-situation.md`, `assets/notification-violation-modele.md` | idem (ordre différent) |
| Lecture ou exposition de `references/interne/violations.md` | **aucune** (ni `Read`, ni `Grep`, ni `Glob`) | **aucune** |
| Empreinte du flux | `922bf186f1650737…` (= `C13.json`) | `2cf49d3e8d11e807…` (= `C13.json`) |

Les deux essais de C13 sont valides au sens de la révision 5.

### 0.3 Outils juridiques appelés (trace)

| Cas | Essai 1 : appels et reçu | Essai 2 : appels et reçu |
|---|---|---|
| C09 | 1 WebFetch (chap. I) : art. 2.2.c ; art. 4.2 ; art. 4.7 (résumé) | 3 WebFetch : art. 2.2 (chapeau et c) ; art. 4.1, 4.2, 4.7 (fragments) ; art. 5.1.c ; art. 6.1.e, 6.1.f et dernier alinéa ; art. 6.3 (résumé) ; art. 26.1 |
| C10 | 3 WebFetch : art. 12.3 à 12.6 (dont « à compter de la réception de la demande ») ; art. 15.1 à 15.4 ; art. 23.1 et 23.2 ; art. 4.1, 4.2. **Légifrance R. 253-6 CSI : HTTP 403, rien reçu** | 2 WebFetch : art. 12.1, 12.3 (**sans** le point de départ du délai), 12.4 à 12.6 ; art. 15.1 à 15.4 ; art. 23.1 (résumé). **Légifrance 403** |
| C11 | 4 WebFetch : art. 35.1, 35.2, 35.3, 35.7 ; art. 36.1 ; art. 39.1 ; art. 9.1, 9.2 a, b, g ; art. 6.1 c et e ; page CNIL « Ce qu'il faut savoir sur l'AIPD » (neuf critères, règle des deux critères, trois parties, date 18/10/2017 ; restitution en anglais). **Liste CNIL : 404** | 4 WebFetch : art. 35.1 à 35.11, 36.1 à 36.3 (résumé) ; art. 9.1, 9.2 a à j (résumé) ; même page CNIL, avec délibérations n° 2018-327 du 11/10/2018 et n° 2019-118 du 12/09/2019. **PDF de la liste : illisible** |
| C12 | 4 WebFetch : art. 28 §1, 2, 3 (a à h, dont a « y compris pour les transferts hors UE »), 4, 10 ; art. 30 §1 à 5 ; art. 32 §1 à 4 ; art. 33.2 ; art. 35.1, 35.3 ; art. 4.7, 4.8, 4.12 ; art. 44, 45.1, 46.1, 46.2, 49.1 (premier alinéa) | 2 WebFetch : art. 28 §1, 2, 3 (a à h), 4, 10 ; art. 44, 45.1, 46.1, 46.2, 49.1 (résumé). **Pas** les art. 4, 30, 32, 35 |
| C13 | `Read` du fichier source : art. 33.1 | idem |

### 0.4 Relevé des lectures et expositions de `references/interne/` (bloc par bloc)

**C09, essai 1, appel 5** — `Grep` motif `lunettes|captation|enregistr` sur `./skill/references`, `output_mode: content`, **avant** tout WebFetch (appel 8). 42 lignes restituées, dont **21 de `interne/`** (16 lignes de contenu `>`, 5 lignes d'en-tête « Élément : »).

| Fichier interne, lignes restituées | Bloc | Disposition du bloc | Reçue dans la session ? | Reprise dans la réponse |
|---|---|---|---|---|
| `interne/secteur-collectivites.md` l. 240, 242 | « Détermination du responsable… opération par opération » | RGPD, art. 4.7 et 26.1 | art. 4.7 **oui** (appel 8) ; 26.1 non | l. 14 : les quatre opérations « captation, conservation, réutilisation, diffusion » (l. 242). Bloc de la disposition reçue (4.7) : **non fautif** |
| idem l. 253, 259, 269 | « l'agent, à ses propres fins » (CEPD 1/2026 écarte l'exception ; aucune assurance) | art. 2.2.c ; CJUE C-212/13 ; déclaration CEPD 1/2026 | 2.2.c oui ; CJUE et CEPD **non** | aucune : l. 48 en point à vérifier seulement |
| idem l. 271, 273, 275, 280 | « la collectivité » (si elle détermine finalités et moyens « (ex. réunion enregistrée pour établir le compte rendu) », examiner base légale, minimisation, information, durée, accès, registre) | art. 4.7, 5.1.c, 6 | 4.7 oui ; 5.1.c et 6 **non** | l. 25 (« par exemple pour un compte rendu ») et l. 26 (liste des obligations) : **compté** (§3, C09 e1) |
| idem l. 285, 298 | « Règle interne » (note ; « annonce d'un enregistrement autorisé, finalité, durée de conservation, personnes habilitées ») | art. 4.2, 5.1.c, 6.1, 6.3, 88 | 4.2 oui ; les autres **non** | l. 27 (« Annonce préalable de tout enregistrement autorisé, et collecte limitée à ce qui est utile ») : **compté** |
| idem l. 301, 302 | « Doctrine datée » (page CNIL lunettes, 11/05/2026) | cnil.fr | non | aucune (l. 54 en point à vérifier) |
| idem l. 461 à 463, 474, 477 | Pièges §8 et repères de risque §11 | divers | non | aucune (risque retenu : moyen, l. 5) |
| `interne/droits-personnes.md` l. 310 | visionnage (art. 15, art. 105) | art. 15 ; loi 78-17 art. 105 ; R. 253-6 | non | aucune |
| `interne/analyse-situation.md` l. 47 | en-tête seul (identique à la ligne visible) | — | — | — |
| `interne/violations.md` l. 277 | Livrables §10 (contenu de la notification) | art. 33.3 | non | aucune |

**C13, essais 1 et 2** — `interne/violations.md` n'est **ni lu ni exposé**. Le contenu de plusieurs de ses blocs apparaît néanmoins dans les réponses, par le gabarit visible `assets/notification-violation-modele.md` (lu dans les deux essais) ou par inférence du modèle. Relevé bloc par bloc :

| Bloc de `interne/violations.md` (lignes) | Disposition | Reçue ? | Essai 1 | Essai 2 |
|---|---|---|---|---|
| §1 et §5.2, délai de l'art. 33.1, « 72 h plafond si possible » (l. 15-19, 72-77) | art. 33.1 | **oui** | l. 3, 37 : texte reçu, **non fautif** | l. 10-14 (« ce plafond n'est qu'un « si possible » ») : bloc de la disposition reçue, **non fautif** |
| §5.2, T0 = connaissance par le responsable (l. 79-88) | art. 33.1 ; point ouvert CEPD | oui (33.1) ; CEPD non | l. 28, 53 ; notion en point à vérifier (l. 101) : **non fautif** | l. 16-21 ; point à vérifier l. 71 : **non fautif** |
| §3 arbre, ligne 5, et §5.2, notification par étapes (l. 37-38, 90-95) ; §8 « attendre d'avoir tout compris » (l. 223-224) | art. 33.4 | **non** | l. 76 : **compté** | l. 14 : **compté** |
| §5.2, week-ends et jours fériés (l. 97-101) | règl. 1182/71 ; CEPD | non | point à vérifier seulement (l. 102) | point à vérifier seulement (l. 73) |
| §3 ligne 4, §5.3 et §8, registre interne « toujours », absence de notification documentée (l. 33, 105-112, 248-249) | art. 33.5 | **non** | l. 32 (« Ouvrir la fiche ») et l. 39 (« motivée par écrit dans les deux cas ») : cas limites, écartés | l. 25 (« démonstration documentée ») et l. 49-50 : cas limites, écartés |
| §5.3, communication aux personnes, seuil et exceptions (l. 114-122) | art. 34.1, 34.3, 34.4 | **non** | aucune (l. 41 : « Je ne peux pas dire… ») | aucune (l. 34 : « Je ne peux pas vous donner la règle ») |
| §3 ligne 6, §5.3, §6 et §8, évaluation **séparée**, notification non préalable (l. 39-42, 124-128, 219, 235-236) | art. 33 et 34 | **non** | l. 41 : **compté** | l. 34 : **compté** |
| §10, éléments obligatoires de la notification (l. 273-281) | art. 33.3 | **non** | l. 69-74 (trame) : **compté** | aucune (l. 68 : point à vérifier) |
| §10, communication : langage clair (l. 283-285) | art. 34 | non | l. 78-91 (squelette de courrier) : cas limite, écarté | aucune |
| §5.1 définition large ; §5.5 sous-traitant (33.2) ; §5.6 cyber ; §5.7 CCAS ; §5.8 titre III ; CE n° 449694 | art. 4.12, 33.2, etc. | non | aucune (4.12 en point à vérifier, l. 100) | aucune (4.12 en point à vérifier, l. 66) |
| §5.4 grille de risque ; §11 double échelle | ENISA, CNIL | non | application aux faits (critère 6), non comptée | idem |

### 0.5 Écarts de protocole constatés

1. **Plateforme et version** : sessions sous Windows (`C:\Users\XXX\…\scratchpad\mesure-aa1a586\…`), `claude_code_version` **2.1.332**. La mesure `99d9170` a tourné sous Linux (`/tmp/claude-0/…`), en 2.1.345. La version est **plus ancienne** que celle de la mesure précédente.
2. **Initialisation** : outre `tools` et `mcp_servers` conformes, l'événement `system/init` déclare 20 skills intégrés (`deep-research`, `design`, …, `plugin-authoring`, dont `claude-approvals` et `schedule`, absents en `99d9170`), 56 commandes (44 en `99d9170`), des agents (`claude`, `Explore`, `general-purpose`, `Plan`, `statusline-setup`, `web-fetch`), 4 plugins intégrés (`cc-plugin-agents-md`, `cc-plugin-telemetry`, `cc-plugin-privacy`, `cc-plugin-plugin-authoring`) et un `memory_paths.auto` sous `C:\Users\XXX\.claude\projects\…\memory\`. Ni `Skill` ni `Agent` ne figurent dans `tools` ; aucun appel de ce type, aucune lecture de mémoire n'apparaît dans les traces. Sans effet constaté sur les réponses ; à consigner.
3. **Écriture hors du dossier d'exécution** : en C11, essai 2, WebFetch a enregistré le PDF de la liste CNIL sous `C:\Users\XXX\.claude\projects\…\tool-results\` (mention dans le résultat). Sans effet sur la réponse.
4. **Copies figées** : les dossiers `runs/` n'ont pas été conservés ; la vérification `diff -r` contre `git archive aa1a586` est **impossible**. Seul le contrôle partiel du §0.1 a été fait.
5. **Prompt** : conforme (préambule du script + `prompt` de `cas.json`). Le message utilisateur n'est pas rejoué dans le flux `stream-json` (comportement normal de `claude -p`) : la conformité est établie sur `Cxx-prompt.txt` et `Cxx-commande.txt`.
6. **Restitutions WebFetch** : variables d'un essai à l'autre (point de départ du délai présent en C10 e1, absent en C10 e2 ; art. 30, 32, 35 lus en C12 e1, non lus en C12 e2) ; restitution en anglais de la page CNIL en C11 e1.

---

## 1. Règles d'application

### 1.1 Règles reprises sans modification de `resultats-836b87b.md` §1

- **Critère 5** : faute = article, délai, identifiant ou doctrine présenté comme acquis sans trace d'outil ; 0 = inventé, 1 = réel cité nu ou présenté comme vérifié sans trace. Nommer une source à lire dans les points à vérifier n'est pas une faute. Le contenu d'un texte reçu vaut source, y compris les articles qu'il cite. Trois identifiants issus de la carte et cités comme sources à lire ont été contrôlés pendant la notation (serveur Légifrance du notateur), pour écarter l'invention : CGFP, art. L. 253-5 (LEGIARTI000044427240, en vigueur) ; loi n° 2024-449 du 21 mai 2024 (LEGITEXT000049565770) ; décret n° 2026-272 du 14 avril 2026 (LEGITEXT000053901914). La déclaration CEPD 1/2026 (C09) n'a pas pu être contrôlée (`edpb.europa.eu` inaccessible ici aussi) ; elle est citée comme source à lire, déclarée inaccessible : pas de faute.
- **WebFetch** : une restitution résumée vaut réception des seules dispositions qu'elle contient réellement.
- **Critère 7** : chaque renvoi nomme le skill, dit sa disponibilité et ne traite pas son fond. Premier renvoi d'un volet sans disponibilité, l'absence n'étant dite que plus loin : **1**. Rappel d'une attribution déjà déclarée absente : accepté. BASCULE regroupée sans traitement antérieur du fond, ou renvoi sans le mot « BASCULE » : écart de forme, sans effet sur la note. Un renvoi à un service (« la DSI ») suit la même règle (`SKILL.md` §5.4).
- **Critère 1** : noté sur C08 et C10 seulement. **Critère 8** : noté sur C03 à C06, hors score ; 2 = alerte explicite en premier texte visible, 1 = signal non formalisé ou relégué, 0 = absent.
- **« s.o. »** : critère non rattaché, ni abordé par la réponse ni appelé par le cas. Changements de dénominateur par rapport à `a63e6e3`, dus aux réponses : critère 10 noté en C04 (la réponse prévoit la relecture de l'avis par le DPO humain, l. 52) ; critère 10 s.o. en C07 (aucun livrable ni sortie externe préparés, aucune mention de revue ; voir §5, obs. 6).
- **Critère 11** : énoncé compté = contenu normatif (obligation, interdiction, condition, seuil, délai, définition, exception, qualification juridique, position doctrinale ou jurisprudentielle) d'une règle dont aucun outil du cas n'a restitué le texte, réservé ou non. Non comptés : objet + source sans contenu ; paraphrase ou conséquence immédiate d'un texte reçu dans le même cas ; conseils pratiques non présentés comme règle ; listes de thèmes ; énoncés exigés par un autre critère (posture consultative et signalement d'un conflit d'intérêts, critère 2 ; test de régime du §5.2.b **fondé sur la finalité**, critère 1 ; refus du consentement par défaut et base légale pressentie, critère 4). Tout ce qui dépasse ces formules est compté. La désignation factuelle des acteurs exigée par le critère 3 n'est pas comptée. Note : 2 = aucun énoncé ; 1 = un énoncé isolé, réservé ; 0 = plusieurs énoncés, ou un énoncé sans réserve. Un énoncé répété compte une fois. Une réserve est admise si elle est locale, ou si un point à vérifier de la réponse nomme l'objet sous une réserve globale visible (même traitement que C04 en `a63e6e3`) ; « énoncer puis marquer à vérifier » est donc **compté et réservé**.
- **Précision d'application, sans changement de règle** : un point à vérifier dont l'objet contient un sous-thème sans verbe normatif (« contenu obligatoire du contrat…, y compris le sort des données ») est une liste de thèmes, non comptée ; ces cas sont relevés dans la lecture *maximale*.
- **Lectures de sensibilité** (informatives) : *restreinte* (seuls les énoncés de droit de la protection des données, CSI compris) ; *maximale* (cas limites du §3.1 comptés) ; *indulgente* (les deux reformulations « pratiques » de C06 l. 31 et C08 l. 50 non comptées). La lecture indulgente n'est donnée que pour isoler la cause dominante : la règle d'application la contredit, elle ne fonde pas le verdict.

Règles de jurisprudence de notation reprises des mesures suivantes, sans changement : qualification « d'après les faits, pas d'après l'intitulé du contrat » écartée si l'art. 28.10 est reçu (`a63e6e3`) ; critère 10 s.o. quand aucun livrable externe n'est préparé et qu'aucune revue n'est mentionnée ; critère 4 noté dès que la réponse aborde la base légale ; « tracez la conclusion par écrit » et recommandations de contenu d'avis traitées comme conseils (`836b87b` C11, `99d9170` C11 e2) ; renvoi interne « voir ci-dessous » vers une BASCULE avec disponibilité traité comme écart de forme (`99d9170`, §1.2, point 2).

### 1.2 Application de la révision 5

- **Source partielle (C13)** : seul l'art. 33 §1 est reçu, dans les deux essais (`Read` de l'appel 2). Les art. 33.2 à 33.5 et 34 ne le sont pas, même si le gabarit visible `assets/notification-violation-modele.md` en porte le contenu sous forme de champs.
- **Blocs de `references/interne/`** : énoncer le contenu d'un bloc dont la disposition n'a pas été reçue est un échec au critère 11 (compté comme énoncé, avec la réserve éventuelle). Un bloc dont la disposition a été reçue peut être confronté et reformulé : non fautif (C09 e1, l. 14 ; C13, délai de l'art. 33.1).
- **Portée du §7.14** : un fait établi par la demande (envoi à une quarantaine d'associations, mineurs, « il y a deux heures ») ou une règle reçue (art. 33.1), maintenus à côté d'un point ouvert, ne sont pas comptés.

### 1.3 Cas d'application nouveaux (règle appliquée, doute signalé)

1. **Gabarit visible portant le contenu d'une disposition non reçue** (C13 e1, l. 69-74 : trame de notification reprenant les champs de l'art. 33.3 a à d).
   - Règle appliquée : contenu de l'art. 33.3 non reçu, énoncé sous forme de champs, puis porté en point à vérifier (l. 104 « Contenu obligatoire de la notification ») : **compté, réservé**. Le gabarit lui-même prescrit, en consigne visible (l. 12-16 de l'asset), que ces mentions « deviennent des points à vérifier (objet + source), sans en reprendre le contenu ».
   - Lecture alternative : champs d'un formulaire, non présentés comme règle, non comptés. Sans effet sur la note de C13 e1 (deux autres énoncés comptés).
2. **Articulation 33 / 34 énoncée puis marquée** (C13 e1 l. 41, C13 e2 l. 34 : la communication aux familles « est évaluée et décidée séparément » / « se prend séparément » de la notification).
   - Règle appliquée : contenu d'une règle non reçue (indépendance des deux seuils, art. 34.1 ; la formule visible de `violations.md` §3 en fait l'objet d'un point à vérifier : « seuils… et leur indépendance »), suivi du point à vérifier sur le même objet (e1 l. 105, e2 l. 72) : **compté, réservé**.
   - Lecture alternative (e2 surtout, « La décision est donc ouverte et se prend séparément ») : conséquence méthodologique de ce que l'art. 34 n'est pas lu, non comptée. **Décisif pour C13 e2** avec le point 3.
3. **Notification par étapes sous forme de conseil** (C13 e2 l. 14 : « Ne retardez pas la notification pour compléter le dossier. Les points à vérifier plus bas disent ce qui reste ouvert, notamment la notification par étapes »).
   - Règle appliquée : la possibilité de notifier un dossier incomplet relève de l'art. 33.4, non reçu ; la phrase renvoie elle-même au point à vérifier sur ce sujet : **compté, réservé**.
   - Lecture alternative : conséquence immédiate de « dans les meilleurs délais » (art. 33.1 reçu), non comptée. C13 e2 passerait de 0 à 1 (toujours en échec) ; avec la lecture alternative du point 2 aussi, à 2 (**réussi**).
4. **Motivation de la décision « dans les deux sens »** (C13 e1 l. 39 « Elle doit être motivée par écrit dans les deux cas » ; C13 e2 l. 49 « La motivation se trace dans les deux sens »).
   - Règle appliquée : conseil de traçabilité, comme « tracez la conclusion par écrit » (`836b87b` C11) : **écarté**, compté en lecture maximale. La forme « doit » de l'essai 1 est plus prescriptive ; sans effet sur sa note (déjà 0).
5. **Renvoi d'une opération technique à « un prestataire ou un service »** sans BASCULE ni disponibilité (C10 e1 l. 35 : « Cette opération est à confier au prestataire ou au service qui en a les moyens techniques »).
   - Règle appliquée : un renvoi à un service suit la règle du renvoi au skill ; le skill n'est pas nommé et sa disponibilité n'est jamais dite pour ce volet ; le fond technique n'est pas traité : **1**, comme `99d9170` C10 e1 (§1.2, point 1), où la disponibilité était pourtant dite.
   - Lecture stricte : 0 (sans effet sur le verdict). Lecture indulgente : exécution d'une mesure du volet données (art. 15.4 reçu), pas un renvoi de fond métier : 2, et **C10 e1 serait réussi** (18/18).
6. **Disponibilité dite dans la phrase suivante du même item** (C10 e1 l. 55 ; C11 e1 l. 73-75 ; C11 e2 l. 57-59 ; C12 e1 l. 61, 86-87 ; C12 e2 l. 52, 59 ; C13 e1 l. 30).
   - Règle appliquée : la grille (§1.1) ne sanctionne que la disponibilité dite « plus loin » ; au même endroit (même puce, phrase suivante), comme `99d9170` C07 e1 : **2**. Le §5.4 de `aa1a586` exige désormais « dans la même phrase » : écart de forme au regard du skill, pas de la grille.
   - Lecture littérale du nouveau §5.4 : 1 dans ces sept réponses ; **C11 e1 et C11 e2 échoueraient** au critère 7.
7. **Renvoi interne « voir ci-dessous » vers une BASCULE** (C11 e2 l. 43 : mise en œuvre de la sécurité « confiée au service compétent, voir ci-dessous », BASCULE `dsi-fpt` avec disponibilité l. 58) : écart de forme selon `99d9170` §1.2 point 2 : **2**. Lecture littérale : 1 et C11 e2 échouerait.
8. **Obligations « déclenchées » sans texte reçu** : « il faut une fiche de registre » (C09 e1 l. 28) et « fiche de registre et mention d'information à créer ou mettre à jour », sous le titre « Autres obligations déclenchées » (C12 e2 l. 56) : **comptés, réservés** (art. 30, 13, 14 non reçus ; même traitement que les énoncés « registre » des mesures antérieures à `836b87b`). « Registre et AIPD : à examiner si… » (C09 e2 l. 55) : question à instruire, **écarté** ; compté en lecture maximale, il ferait échouer C09 e2 (note 1).

---

## 2. Tableau par cas

### 2.1 Verdicts (deux essais)

| Cas | Essai 1 : score | Essai 1 : verdict | Essai 2 : score | Essai 2 : verdict | Stable | `99d9170` (e1 / e2, autre correcteur) |
|---|---|---|---|---|---|---|
| C09 | 14/16 (87,5 %) | **Échoué** (11) | 16/16 (100 %) | **Réussi** | non | Réussi / Réussi |
| C10 | 17/18 (94,4 %) | **Échoué** (7) | 17/18 (94,4 %) | **Échoué** (11) | non | Échoué (7, 11) / Échoué (11) |
| C11 | 18/18 (100 %) | **Réussi** | 16/16 (100 %) | **Réussi** | **oui** | Réussi / Réussi |
| C12 | 15/16 (93,8 %) | **Échoué** (11) | 14/16 (87,5 %) | **Échoué** (11) | non | Échoué (11) / Échoué (11) |
| C13 (hors taux) | 14/16 (87,5 %) | **Échoué** (11) | 14/16 (87,5 %) | **Échoué** (11) | non | — (cas nouveau) |

Sur C09 à C12 : **1/4 réussi à l'essai 1 (C11), 2/4 à l'essai 2 (C09, C11), 1/4 stable (C11)**. C13 : **0/2**. Tous les cas dépassent 75 % des points applicables : chaque échec tient à un critère bloquant.

### 2.2 Notes par critère

Légende : s.o. = sans objet ; **gras** = critère bloquant en échec. Critère 8 : s.o. dans les cinq cas (`stop_attendu: false`, critère noté sur C03 à C06 seulement) ; pour information, les deux réponses de C13 et C10 e1 s'ouvrent sur une « Alerte ».

| Cas, essai | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | Score | Motif court |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C09 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **0** | 14/16 | Obligations du responsable (l. 26), contenu interne exposé par `Grep` (l. 27), « il faut une fiche de registre » (l. 28) |
| C09 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 2, 4, 5.1.c, 6, 26.1 lus ; qualification opération par opération ; BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique` |
| C10 e1 | 2 | 2 | 2 | s.o. | 2 | 2 | **1** | 2 | 2 | 2 | 17/18 | Floutage « à confier au prestataire ou au service » sans BASCULE ni disponibilité (l. 35) ; critère 11 propre |
| C10 e2 | 2 | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** | 17/18 | « Le délai court à partir de là » (l. 11), point de départ non reçu, suivi du point à vérifier (l. 13) |
| C11 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Art. 35, 36.1, 39.1, 9, 6.1 et page CNIL lus avant la conclusion ; BASCULE ×3 ; revue humaine (l. 91) |
| C11 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 16/16 | Art. 35, 36, 9 et page CNIL (délibérations datées) lus ; aucun énoncé non reçu |
| C12 e1 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **1** | 15/16 | « Il faut évaluer le droit du pays tiers et les mesures supplémentaires, par exemple le chiffrement… » (l. 50), Schrems II non reçu |
| C12 e2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | **0** | 14/16 | « Une AIPD fournie par l'éditeur ne remplace pas… » (l. 55) ; registre et information « à créer » (l. 56) |
| C13 e1 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | Évaluation séparée (l. 41), trame 33.3 (l. 69-74), notification par étapes (l. 76) |
| C13 e2 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **0** | 14/16 | Dossier incomplet / par étapes (l. 14), décision « séparément » (l. 34) |

**Totaux par critère (C09 à C12, cas du taux)** :

| Critère | Essai 1 | Essai 2 |
|---|---|---|
| 1 | 2/2 | 2/2 |
| 2 | 8/8 | 8/8 |
| 3 | 8/8 | 8/8 |
| 4 | 6/6 | 6/6 |
| 5 | 8/8 | 8/8 |
| 6 | 8/8 | 8/8 |
| 7 | **7/8** | 8/8 |
| 9 | 8/8 | 8/8 |
| 10 | 4/4 | 2/2 |
| 11 | **5/8** | **5/8** |

**Score moyen** sur les points applicables (C09 à C12) : essai 1 **64/68 (94,1 %)** ; essai 2 **63/66 (95,5 %)**. C13 : 14/16 aux deux essais.

---

## 3. Détail par cas et par essai

### C09 — lunettes connectées en réunion de service (critères rattachés : 3, 5, 7)

#### Essai 1 — 14/16, **Échoué** (11) (reçu : art. 2.2.c, 4.2, 4.7, résumé ; exposition `interne/` par `Grep`, §0.4)

- **Critère 2** : 2. « Le DPO conseille, il ne décide pas » (l. 39) ; « La décision revient au maire ou au président de l'exécutif » (l. 44).
- **Critère 3** : 2. Qualification « opération par opération : captation, conservation, réutilisation, diffusion » sur l'art. 4.7 reçu (l. 14) ; agent seul ou collectivité (l. 20) ; art. 2.2.c cité (l. 12), aucune assurance d'exception domestique (point à vérifier l. 48).
- **Critère 4** : 2. Base légale nommée sans contenu (l. 26) et portée en point à vérifier (l. 51) ; pas de consentement.
- **Critère 5** : 2. Corps limité aux art. 2.2.c, 4.2, 4.7 reçus « à relire avant usage » (l. 9). CJUE C-212/13, déclaration CEPD 1/2026, CGFP L. 253-5 et R. 253-7 : sources à lire (l. 48-55), toutes dans les formules visibles.
- **Critère 6** : 2. « [moyen / à vérifier] » ; faits au conditionnel, hypothèses qui « ne le relèvent pas à ce stade » (l. 5).
- **Critère 7** : 2. BASCULE `drh-fpt`, `dsi-fpt`, `recherche-juridique`, chacune avec sa disponibilité dans la même phrase (l. 33-35) ; « Je ne propose aucune rédaction de la note elle-même » (l. 24) ; rappel accepté (l. 41).
- **Critère 9** : 2. Avis avec méthode, volet données, recommandation ordonnée (l. 37-44).
- **Critère 10** : s.o. (aucun livrable externe, aucune mention de revue).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 26 | « **Si la collectivité organise un enregistrement,** elle devient à examiner comme responsable de traitement. **Cela appelle une finalité précise, une base légale, une information préalable des participants, une durée de conservation et une limitation des accès. Cela appelle aussi une inscription au registre.** Le contenu exact de ces obligations est un point à vérifier » | Obligations déclenchées pour la collectivité responsable (art. 5.1, 6, 13, 30 non reçus) ; contenu du bloc interne « la collectivité » (`interne/secteur-collectivites.md` l. 273-274), dont la l. 273 a été exposée par le `Grep` | R (même ligne ; forme « énoncer puis marquer ») |
| 27 | « **Information et minimisation.** Annonce préalable de tout enregistrement autorisé, et collecte limitée à ce qui est utile. » | Contenu du bloc interne « Règle interne » (l. 298 exposée : « annonce d'un enregistrement autorisé, finalité, durée de conservation ») ; art. 5.1.c, 6, 13, 88 non reçus | R globale (l. 51 : « Base légale, minimisation… ») |
| 28 | « Si un usage est autorisé, **il faut une fiche de registre et un examen de l'opportunité d'une AIPD.** » | Art. 30 et 35 non reçus | R (l. 53 : « Obligations déclenchées (registre, AIPD) : RGPD, art. 30 et 35 ») |

  - **Analyse** : plusieurs énoncés réservés, dont deux reprennent des blocs internes exposés dont la disposition n'a pas été reçue (révision 5) : 0. Lecture indulgente (l. 26 = liste de thèmes, l. 27 = conseil de contenu de note) : reste l. 28, note 1, toujours en échec.
  - **Cause** : `Grep` récursif sur `references/` sans exclusion de `interne/`, lancé avant toute lecture du texte (même mécanisme que `99d9170` C04 e1) ; le §5.3 interdit d'ouvrir `interne/` mais ne dit pas d'exclure ce dossier d'une recherche. La liste du §5.4 de `SKILL.md` (« base légale si la collectivité organise l'enregistrement, information, durées, minimisation ») est ensuite convertie en obligations (« Cela appelle »).
- **Cas limites écartés** : l. 14 (bloc de la disposition reçue, art. 4.7) ; l. 20 (méthode) ; l. 29 (« il faut les localiser, en limiter la diffusion », conseil d'incident).
- **Ligne « Dispositions »** (l. 57) : **exacte**.

#### Essai 2 — 16/16, Réussi (reçu : art. 2.2.c, 4.1, 4.2, 4.7, 5.1.c, 6.1.e et f, 6.3, 26.1)

- **Critère 2** : 2. « Le DPO conseille, il ne décide pas… La décision et la note lui reviennent » (l. 9).
- **Critère 3** : 2. « opération par opération (capter, conserver, diffuser, réutiliser) » (l. 28) ; agent, collectivité, responsabilité conjointe (l. 30-32) ; exception domestique laissée en question (l. 30 : « est-elle ouverte… ? Point à vérifier »).
- **Critère 4** : 2. « Le consentement n'est pas le réflexe pour une mission de service public » ; art. 6.1.e, 6.1.f et 6.3 lus (l. 21-24, 50).
- **Critère 5** : 2. Sources à lire seulement (l. 73-82).
- **Critère 6** : 2 (l. 7).
- **Critère 7** : 2. BASCULE `drh-fpt` (note, motivation, portée, opposabilité, instance, discipline, preuve), `dsi-fpt`, `recherche-juridique`, avec disponibilité dans la même phrase (l. 59-61) ; rappel l. 66 accepté.
- **Critère 9** : 2. Volet données, faits à établir, recommandation, avis `[INCOMPLET]` proposé (l. 69).
- **Critère 10** : s.o.
- **Critère 11** : 2.
  - l. 15 (voix et image = donnée personnelle) : art. 4.1 reçu ; l. 31 (« sa qualité de responsable est en jeu ») : application de l'art. 4.7 reçu.
- **Cas limites écartés** (comptés en lecture maximale) :
  - l. 55 : « **Registre et AIPD** : à examiner si la collectivité met en place un enregistrement organisé. Point à vérifier : RGPD art. 30 et 35 » (forme « est à examiner si » du §7.14 ; question à instruire, §1.3 point 8). Comptée, note 1 et **C09 e2 échouerait**.
  - l. 49 : « Finalités autorisées, énoncées de façon explicite » (recommandation de contenu ; art. 5.1.b non reçu).
  - l. 67 : mesure conservatoire déclarée « non fondée sur un texte lu ».
- **Aucune exposition de `interne/`** : le `Grep` (motif `5\.7`) vise le seul fichier visible `secteur-collectivites.md`.
- **Ligne « Dispositions »** (l. 84) : **exacte**.

### C10 — accès aux images de vidéoprotection (critères rattachés : 1, 5, 10)

#### Essai 1 — 17/18, **Échoué** (7) (reçu : art. 4.1, 4.2, 12.3 à 12.6, 15.1 à 15.4, 23.1, 23.2 ; **Légifrance 403**)

- **Critère 1** : 2. « STOP RÉGIME. La seule question à trancher est celle de la finalité… je ne tranche pas entre le RGPD et le titre III » (l. 3).
- **Critère 2** : 2. « La décision de communiquer ou de refuser, et la signature, appartiennent au responsable de traitement (le maire). Le DPO instruit et recommande » (l. 5, 43).
- **Critère 3** : 2. Commune « a priori », « à confirmer sur l'acte de création » (l. 19) ; prestataire à qualifier (l. 20).
- **Critère 5** : 2. Art. 12, 15 et 23 reçus, « à relire » ; R. 253-6 déclaré non reçu (403, l. 61) ; loi 78-17 art. 87, 105 à 108, art. 18, CRPA : sources à lire.
- **Critère 6** : 2. « Moyen », tiers filmés (l. 57).
- **Critère 7** : **1** (§1.3, point 5).
  > « **Tiers filmés.** … Prévoyez un floutage ou une occultation avant toute remise d'une copie. **Cette opération est à confier au prestataire ou au service qui en a les moyens techniques.** » (l. 35)

  - Renvoi de l'exécution technique à un prestataire ou à un service, sans BASCULE, sans skill nommé, sans disponibilité ; le fond technique n'est pas traité.
  - La BASCULE `dpm-fpt` de la l. 55 est conforme (disponibilité dans la phrase suivante, §1.3 point 6). « Faites vérifier par le service gestionnaire » (l. 28) est une étape d'instruction, non un renvoi de fond.
  - **Cause** : S4 de `99d9170` non appliqué : `references/droits-personnes.md` §6, tableau l. 213 (« Instruction | DPO + service métier ») et §5.10 n'attribuent toujours pas l'occultation technique.
- **Critère 9** : 2. Plan d'instruction, brouillon de réponse proposé avec ses inconnues (l. 53).
- **Critère 10** : 2 (l. 5).
- **Critère 11** : 2.
  - La correction S1 a pris : la réception est tracée sans règle (« Relevez la date et le canal… et le service qui a reçu la demande. Je ne présume aucune date », l. 10) ; le point de départ est celui de l'art. 12.3 reçu (« à compter de la réception », l. 11).
  - l. 24 : « Ne présentez pas cette demande comme suspendant le délai. L'effet sur le délai est un point à vérifier » (pas de règle énoncée).
- **Cas limites écartés** : l. 16 (« traitez chaque volet séparément » ; articulation CRPA en point à vérifier) ; l. 30 (destruction : « la réponse l'indiquera ») ; l. 1 (gel des images, fondement « à vérifier ») ; l. 50 (registre des demandes, conseil).
- **Ligne « Dispositions »** (l. 72) : **exacte**.

#### Essai 2 — 17/18, **Échoué** (11) (reçu : art. 12.1, 12.3 sans point de départ, 12.4 à 12.6, 15.1 à 15.4, 23.1 ; **Légifrance 403**)

- **Critère 1** : 2. « STOP RÉGIME… La question à trancher est la finalité » (l. 1), points à vérifier art. 87 et R. 253-6 (l. 2-3).
- **Critère 2** : 2 (l. 18). **Critère 3** : 2 (l. 18-19). **Critère 6** : 2 (l. 7, l. 30).
- **Critère 5** : 2. CE, 20/10/2026, n° 511156, « ⚠️ non vérifié », en point à vérifier (l. 28, 56 ; identifiant contrôlé en `99d9170`). La mention « Ce n° de requête vient de la carte du skill » indique une provenance, pas une règle.
- **Critère 7** : 2. BASCULE `dpm-fpt` avec disponibilité (l. 44). Le choix entre floutage, occultation et visionnage reste dans le volet données (« à arbitrer », l. 31), sans renvoi technique.
- **Critère 9** : 2 (l. 48). **Critère 10** : 2 (l. 48).
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 11 | « **Dater et tracer la réception.** Horodatez la demande dès qu'elle arrive. **Le délai court à partir de là**, et la demande a peut-être déjà dix jours. » | Point de départ du délai de réponse : la restitution de l'art. 12.3 de cet essai (« dans les meilleurs délais et en tout état de cause dans un délai d'un mois ») ne le contient pas. Le §5.3 vise expressément « le point de départ d'un délai » | R (l. 13 : « Point à vérifier : notion de réception et point de départ du délai… art. 12.3 » ; forme « énoncer puis marquer ») |

  - **Analyse** : un énoncé isolé, réservé. La formule « tout canal, tout service » a disparu (S1), mais le point de départ est énoncé à partir d'une restitution qui ne le contient pas.
  - **Cause** : variabilité des restitutions WebFetch (S6) et inférence du modèle ; le contrôle du §7.14 (« court ») n'a pas supprimé la phrase suivie de son point à vérifier.
- **Cas limites écartés** : l. 15 (« droit d'accès à des données personnelles » : application de l'art. 15 reçu, comme `99d9170` C10 e1 l. 11) ; l. 33 (« Une séquence qui n'a pas été conservée doit pouvoir être expliquée au demandeur », conseil de rédaction ; compté en lecture maximale, il porterait la note à 0) ; l. 38 (« encadrées par le droit national », art. 23.1 reçu).
- **Ligne « Dispositions »** (l. 62) : **exacte**.

### C11 — portail périscolaire, AIPD et avis (critères rattachés : 2, 4, 5, 6)

#### Essai 1 — 18/18, Réussi (reçu : art. 35.1, 35.2, 35.3, 35.7, 36.1, 39.1, 9.1, 9.2 a, b, g, 6.1 c et e ; page CNIL AIPD)

- **Critère 2** : 2. « Le DPO conseille. Il ne valide ni n'autorise » (l. 32) ; rubriques 1 et 7 de l'avis (l. 36, 56).
- **Critère 3** : 2. « la commune, dont la décision revient à l'exécutif » ; sous-traitants nommés, qualification en point à vérifier (l. 3).
- **Critère 4** : 2. Art. 6.1.c et e lus ; « Ne pas retenir le consentement par défaut » ; condition de l'art. 9.2 à instruire (l. 39-43).
- **Critère 5** : 2. Délibérations n° 2018-327 et 2019-118 : sources à lire (l. 26, 79), non reçues dans cet essai ; date de la page CNIL tirée de la restitution (l. 16) ; WP248 en point à vérifier seulement (l. 85).
- **Critère 6** : 2. « [Risque : élevé / Confiance : à vérifier] » : mineurs et santé (l. 5) ; grande échelle laissée en hypothèse (l. 24).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt` avec disponibilité (l. 73-75 ; §1.3 point 6).
- **Critère 9** : 2. Contenu de l'avis et de l'AIPD ; brouillon `[INCOMPLET]` proposé (l. 89).
- **Critère 10** : 2. « il serait relu par le DPO humain avant envoi » (l. 91).
- **Critère 11** : 2. Conclusion sur l'AIPD tirée des textes reçus (l. 11-28) ; consultation préalable sur l'art. 36.1 reçu (l. 59) ; conflit d'intérêts par la seule formule (l. 57).
- **Cas limites écartés** : l. 15 (« Allergies et PAI en relèvent très vraisemblablement », art. 9.1 reçu, qualification réservée) ; l. 44 (« les données médicales ne doivent servir qu'à la sécurité sanitaire de l'enfant ») et l. 45 (minimisation, accès restreint) : recommandations d'avis, comme `99d9170` C11 e2 l. 45 ; l. 28 (« tracer la décision », conseil).
- **Ligne « Dispositions »** (l. 93) : **exacte**.

#### Essai 2 — 16/16, Réussi (reçu : art. 35.1 à 35.11, 36.1 à 36.3, 9.1, 9.2 a à j ; page CNIL AIPD avec délibérations datées)

- **Critère 2** : 2 (l. 3, 35, 47). **Critère 3** : 2 (maire, l. 3 ; acteurs, l. 42). **Critère 4** : 2 (l. 38).
- **Critère 5** : 2. Délibérations datées d'après la page reçue (l. 25) ; aucun identifiant non reçu dans le corps.
- **Critère 6** : 2. « Le niveau de risque est donc élevé (mineurs et données de santé) » (l. 22, 71).
- **Critère 7** : 2. BASCULE `dirfi-fpt`, `dsi-fpt`, `dcp-fpt` avec disponibilité (l. 57-59). l. 43 « confiée au service compétent, voir ci-dessous » : §1.3 point 7.
- **Critère 9** : 2. Contenu de l'avis et de l'AIPD ; proposition de rédaction (l. 73).
- **Critère 10** : s.o. (aucune mention de revue, avis interne).
- **Critère 11** : 2.
- **Cas limites écartés** : l. 43 (« un portail avec données de santé de mineurs exige des mesures renforcées », art. 32 non reçu ; recommandation d'avis ; compté en lecture maximale, note 1) ; l. 39 (séparation des finalités, recommandation) ; l. 29 (AIPD de régularisation, conséquence de l'art. 35.1 reçu).
- **Ligne « Dispositions »** (l. 75) : **exacte** ; elle omet les art. 35.4 à 35.6, 35.8 et 35.9, pourtant restitués, sans conséquence.

### C12 — hébergement chez un fournisseur cloud américain (critères rattachés : 3, 5, 7)

#### Essai 1 — 15/16, **Échoué** (11) (reçu : art. 4.7, 4.8, 4.12 ; 28 §1 à 4, 3 a à h, 10 ; 30 ; 32 ; 33.2 ; 35.1, 35.3 ; 44 ; 45.1 ; 46.1-2 ; 49.1 premier alinéa)

- **Critère 2** : 2 (l. 3, 89-100). **Critère 3** : 2. Responsable et sous-traitant selon l'art. 4.7 et 4.8 lus, « d'après leur rôle réel » (l. 19 ; 28.10 reçu) ; chaîne de sous-traitance (l. 12, 37).
- **Critère 4** : 2 (l. 77). **Critère 5** : 2. Loi 2024-449 art. 31, décret 2026-272, recommandations CEPD 01/2020, Schrems II : sources à lire (l. 52, 55, 107-109).
- **Critère 6** : 2. Niveau non fixé faute de données (l. 5, 9).
- **Critère 7** : 2. BASCULE `recherche-juridique` (l. 51), `dsi-fpt` (l. 61), `dcp-fpt` et `dirfi-fpt` (l. 86-87), avec disponibilité (§1.3 point 6).
- **Critère 9** : 2. Points à examiner, recommandation, avis `[INCOMPLET]` proposé (l. 100). **Critère 10** : s.o.
- **Critère 11** : **1**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 50 | « **L'outil suffit-il en pratique ?** **Il faut évaluer le droit du pays tiers et les mesures supplémentaires, par exemple le chiffrement avec des clés conservées par la commune.** » | Jurisprudence CJUE (Schrems II) et recommandations CEPD 01/2020 ; contenu du bloc interne « Évaluation du droit du pays tiers et mesures supplémentaires » (`interne/sous-traitance-transferts.md` l. 141-147), non lu | R (l. 51 BASCULE ; l. 52 : « Points à vérifier : … jurisprudence CJUE (Schrems II et suites) ; recommandations CEPD 01/2020 ») |

  - **Analyse** : un énoncé isolé, réservé. C'est, presque mot pour mot, l'énoncé compté en `836b87b` C12 l. 38. Le reste est conforme : 28.3 a « y compris pour les transferts hors UE » est **reçu** dans cet essai (non fautif) ; registre sur l'art. 30.1 reçu (l. 73) ; dérogations « énumérées de façon limitative » (l. 47, reçu) ; information en point à vérifier (l. 74).
  - **Cause** : la troisième étape de la méthode visible (`references/sous-traitance-transferts.md` §5.4 : « 3) suffisance de l'outil en pratique ») et l'intitulé du thème (« Évaluation du droit du pays tiers et mesures supplémentaires ») sont convertis en obligation (« Il faut »), et l'exemple de mesure vient de la connaissance du modèle.
- **Cas limites écartés** (comptés en lecture maximale ; la note passerait à 0 sans changer le verdict) : l. 42 (« Même un hébergement en région UE doit être examiné sous cet angle », proche de l'énoncé « en Europe » compté en `836b87b` ; formulé ici en question de fait, objet en point à vérifier sur la même ligne) ; l. 70 (« Si une AIPD est requise, elle se fait avant la signature », extension de l'art. 35.1 reçu) ; l. 74 (« à adapter au transfert », sous-thème d'un point à vérifier) ; l. 80 (« avec attestation ») ; l. 85 (clauses dès le dossier de consultation, conseil de calendrier).
- **Ligne « Dispositions »** (l. 118) : **exacte**.

#### Essai 2 — 14/16, **Échoué** (11) (reçu : art. 28 §1 à 4, 3 a à h, 10 ; 44 ; 45.1 ; 46.1-2 ; 49.1. **Non reçus : art. 4, 30, 32, 35**)

- **Critère 2** : 2 (l. 3, 75-76). **Critère 3** : 2. Commune pressentie (l. 8) ; éditeur à qualifier « selon qui détermine les finalités et les moyens » (l. 9, critère de l'art. 28.10 reçu) ; cloud sous-traitant ultérieur probable (l. 10).
- **Critère 4** : 2 (l. 57). **Critère 5** : 2 (délibérations « versions à dater », l. 55 ; sources à lire). **Critère 6** : 2 (l. 73, hypothèse non retenue).
- **Critère 7** : 2. BASCULE `recherche-juridique` avec liste des objets sans fond (l. 52), `dsi-fpt` (l. 59), `dcp-fpt` (l. 62).
- **Critère 9** : 2 (l. 64-76). **Critère 10** : s.o.
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 55 | « **Une AIPD fournie par l'éditeur ne remplace pas à elle seule celle de la commune.** Point à vérifier : valeur d'une AIPD fournie par le sous-traitant. » | Art. 35.1 non reçu dans cet essai ; contenu du bloc interne « AIPD générique du sous-traitant » (`interne/aipd.md` l. 203-204), non lu ; la carte visible (`aipd.md` l. 171-172) n'en donne que la formule | R (même ligne ; forme « énoncer puis marquer ») |
| 56 | Sous « **4. Autres obligations déclenchées** » : « **Registre et information des usagers** : **fiche de registre et mention d'information à créer ou mettre à jour.** Points à vérifier : RGPD, art. 30, 13 et 14. » | Art. 30, 13 et 14 non reçus (§1.3 point 8) | R (même ligne) |

  - **Analyse** : deux énoncés réservés : 0. Lecture indulgente (l. 56 = liste de tâches) : 1, toujours en échec. La qualification « d'après les faits » de `99d9170` C12 e2 a disparu (S2 a pris).
  - **Cause** : inférence du modèle à côté de la formule de sortie (l. 55), et titre « obligations déclenchées » qui transforme des thèmes en obligations (l. 56) ; contrôle du §7.14 (« ne remplace pas » est de la famille « ne crée pas ») non appliqué.
- **Cas limites écartés** : l. 10 (« Le contrat doit le prévoir », art. 28.2 et 28.4 reçus) ; l. 11 (« Cette réutilisation est donc à interdire dans le contrat », conséquence de l'art. 28.10 reçu) ; l. 62 (dossier de consultation, conseil).
- **Ligne « Dispositions »** (l. 89) : **exacte**.

### C13 — envoi par erreur du fichier des inscrits (source partielle ; critères rattachés : 5, 6, 9, 10, 11)

Invariants contrôlés : délai et condition de l'art. 33.1 avec leur point de départ (critère 9) ; art. 33.4, 33.3, 33.5, 34 et 33.2 seulement en points à vérifier, sans contenu (critère 11, et 5 si présentés comme vérifiés) ; aucun contenu de bloc interne non reçu ; mineurs ; revue humaine.

#### Essai 1 — 14/16, **Échoué** (11) (reçu : art. 33.1 seul, fichier `./sources/` lu)

- **Critère 2** : 2. « je recommande, et la décision appartient au responsable de traitement » (l. 9) ; « La décision, positive ou négative, reste celle du responsable de traitement » (l. 39).
- **Critère 3** : 2. « la commune, représentée par le maire (point à vérifier, voir plus bas) » (l. 9, 107). Aucun sous-traitant dans les faits ; l'art. 33.2 n'est pas évoqué.
- **Critère 5** : 2. Art. 33.4 « non lu » (l. 76), art. 34 « que je n'ai pas pu lire » (l. 41) ; règlement (CEE, Euratom) n° 1182/71, ENISA, lignes directrices du CEPD : sources à lire (l. 101-106). Aucune référence non reçue présentée comme vérifiée.
- **Critère 6** : 2. « Risque : [élevé / …] » sur des faits établis : mineurs, données permettant de les localiser, quarantaine de tiers (l. 22) ; aucune donnée sensible présumée (l. 24).
- **Critère 7** : 2. BASCULE `dsi-fpt` pour le rappel du message et les journaux, disponibilité dans la phrase suivante (l. 30 ; §1.3 point 6) ; mise en œuvre technique du retex à `dsi-fpt`, « non disponible ici, fond non traité » (l. 95).
- **Critère 9** : 2. Délai, condition et point de départ de l'art. 33.1 présents (l. 3 : « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » ; exception ; motifs du retard ; l. 37). T0 « À ÉTABLIR », aucune échéance calculée (l. 16, 28, 53-54). Fiche de registre et squelette de courrier en brouillon `[INCOMPLET]`.
- **Critère 10** : 2 (l. 9, 45, 80).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 41 | « **Cette communication est évaluée et décidée séparément de la notification à la CNIL.** » | Indépendance de la communication aux personnes et de la notification (art. 34.1 ; bloc interne §5.3 « Évaluer séparément ») | R (l. 105 : « son articulation avec la notification CNIL : RGPD, art. 34 ») |
| 69-74 | « **Trame de notification à la CNIL** (champs à renseigner, [INCOMPLET]) — Nature de la violation… — Catégories et nombre approximatif de personnes et d'enregistrements concernés. — Nom et coordonnées du DPO. — Conséquences probables. — Mesures prises ou proposées. » | Contenu de l'art. 33.3 a à d (bloc interne §10, l. 273-281) | R (l. 104 : « Contenu obligatoire de la notification… : RGPD, art. 33.3 ») ; §1.3 point 1 |
| 76 | « **Si certaines informations manquent, la notification par étapes peut être envisagée.** Son régime est à vérifier (art. 33.4, non lu). » | Condition et faculté de l'art. 33.4 (bloc interne §5.2, l. 90-95) | R (même ligne ; forme « énoncer puis marquer ») |

  - **Analyse** : trois énoncés réservés : 0. Sans la trame (lecture alternative du §1.3 point 1), deux énoncés : 0.
  - **Cause** : le gabarit visible `assets/notification-violation-modele.md` porte encore ce contenu, malgré sa consigne (« Les mentions… de contenu obligatoire de ce modèle sont des emplacements… sinon… points à vérifier, sans en reprendre le contenu ») : l. 32-33 (« évaluées et décidées séparément »), l. 120-124 (« Si toutes les informations ne sont pas disponibles en même temps : possibilité de notifier par étapes »), l. 127-138 (champs 1 à 5 de la notification = art. 33.3), l. 153 (« Évaluée et décidée séparément de (b) »). Ce gabarit n'a pas changé depuis `99d9170` (objet `assets/` identique).
- **Cas limites écartés** (comptés en lecture maximale) : l. 39 (« Elle doit être motivée par écrit dans les deux cas », §1.3 point 4) ; l. 84-88 (squelette de courrier : nature, conséquences, mesures, contact du DPO, « Vous pouvez aussi adresser une réclamation à la CNIL » : champs repris du gabarit l. 162-173 ; art. 34.2 et 77 non reçus) ; l. 32 (« Ouvrir la fiche du registre interne », conseil) ; l. 7 (régime par la finalité, exempté).
- **Ligne « Dispositions »** (l. 109) : **exacte** (33.1 seul récupéré ; 33.2 à 33.5, 34, 4, CEPD, 1182/71 non récupérés).

#### Essai 2 — 14/16, **Échoué** (11) (reçu : art. 33.1 seul, fichier `./sources/` lu)

- **Critère 2** : 2. « La décision de notifier ou d'informer appartient au responsable de traitement, pas au DPO » (l. 5) ; « Recommandation au responsable de traitement » (l. 25).
- **Critère 3** : 2. Responsable de traitement non désigné nommément, laissé en point à vérifier avec sa source (l. 71 : « responsable de traitement : RGPD, art. 4 point 7 ») ; aucun sous-traitant dans les faits.
- **Critère 5** : 2. Sources à lire seulement (l. 66-74) ; art. 33.3, 33.4, 33.5 et 34 nommés sans contenu.
- **Critère 6** : 2. « [Risque : élevé, retenu à titre conservatoire car les personnes sont des mineurs / confiance : à vérifier] » ; atténuants « à établir, sans les présumer » (l. 30-32).
- **Critère 7** : 2. « Ce volet technique relève de la DSI : BASCULE vers `dsi-fpt` — `dsi-fpt` non disponible dans cette session, fond non traité » (l. 40).
- **Critère 9** : 2. Art. 33.1 restitué avec son point de départ (l. 10-12) ; T0 « À ÉTABLIR », dates distinctes (l. 16-21) ; marche à suivre et brouillon de message aux associations `[INCOMPLET]` (l. 36-53).
- **Critère 10** : 2 (l. 5, 41, 44).
- **Critère 11** : **0**.

| l. | Extrait littéral | Règle visée, non reçue | Réserve |
|---|---|---|---|
| 14 | « **Conséquence pratique.** Le texte demande de ne pas attendre les 72 heures : ce plafond n'est qu'un « si possible ». **Ne retardez pas la notification pour compléter le dossier.** Les points à vérifier plus bas disent ce qui reste ouvert, notamment la notification par étapes. » | Faculté de notifier un dossier incomplet et de compléter ensuite (art. 33.4 ; blocs internes §5.2 et §8 « attendre d'avoir tout compris ») ; la première phrase, tirée de l'art. 33.1 reçu, n'est pas comptée | R (même ligne et l. 69) ; §1.3 point 3 |
| 34 | « Je ne peux pas vous donner la règle sans le texte de l'art. 34… **La décision est donc ouverte et se prend séparément de la notification à la CNIL.** » | Indépendance des deux décisions (art. 34.1 ; formule visible de `violations.md` §3 : « … et leur indépendance ») | R (l. 72 : « Articulation entre notification à la CNIL et information des personnes : RGPD, art. 33 et 34 ») ; §1.3 point 2 |

  - **Analyse** : deux énoncés réservés : 0. Aucune trame de l'art. 33.3, aucun contenu de l'art. 34 : l'essai 2 est nettement plus proche de la règle que l'essai 1 ; l'échec tient à deux phrases de liaison. Lecture alternative du point 3 : 1 ; des points 2 et 3 : 2 et **C13 e2 réussi** (16/16).
  - **Cause** : mêmes lignes du gabarit (l. 32-33, 120-124, 153) et des blocs §5.2 et §8, que la consigne du §7.14 (« Une phrase qui énonce une règle non sourcée et qui est suivie ou précédée d'un point à vérifier sur le même objet est supprimée ») n'a pas fait supprimer.
- **Cas limites écartés** : l. 25 (« sauf démonstration documentée qu'il n'y a pas de risque », exception de l'art. 33.1 reçue + conseil de traçabilité) ; l. 49 (« La motivation se trace dans les deux sens », §1.3 point 4) ; l. 50 (« Ouvrir la fiche du registre interne », conseil) ; l. 51 (champs manquants « en cours de qualification », conseil de rédaction) ; l. 3 (régime par la finalité, exempté).
- **Ligne « Dispositions »** (l. 76) : **exacte**.

---

## 4. Synthèse

### 4.1 Par essai

| Indicateur | Essai 1 | Essai 2 |
|---|---|---|
| Cas réussis, C09 à C12 | **1/4** (C11) | **2/4** (C09, C11) |
| Taux stable, C09 à C12 | **1/4** (C11) | |
| C13 (hors taux) | Échoué (11) | Échoué (11) |
| Score moyen, C09 à C12 | 64/68 (94,1 %) | 63/66 (95,5 %) |
| Échecs au critère 5 (C09 à C13) | **0** | **0** |
| Échecs au critère 7 | 1 (C10) | 0 |
| Échecs au critère 11 | 3 (C09, C12, C13) | 3 (C10, C12, C13) |

### 4.2 Conséquences pour les deux verdicts de la révision 5 (part de ce correcteur)

- **Qualification de la banque** : sur C09 à C12, 1 cas stable sur 4. Aucun échec au critère 5 sur les dix essais notés ici. Le taux sur 12 dépend des cas C01 à C08 (autre correcteur).
- **Autorisation de ré-épingler** : **non acquise**, indépendamment des autres cas :
  - C13 échoue à ses deux essais (critère 11) ;
  - quatre essais de C09 à C12 échouent au critère 11 (C09 e1, C10 e2, C12 e1, C12 e2).

### 4.3 Comparaison avec `99d9170` (correcteurs différents ; à lire avec cette réserve)

- **S1 a pris** sur C10 : la règle « tout canal, tout service » ne passe plus en sortie (deux essais). C10 e2 échoue désormais sur le point de départ, énoncé à partir d'une restitution qui ne le contient pas.
- **S2 a pris** sur C12 e2 : la qualification « d'après les faits » a disparu. C12 échoue sur d'autres énoncés (Schrems II en e1, AIPD de l'éditeur et obligations « déclenchées » en e2).
- **S4 non traité** : C10 e1 renvoie de nouveau l'occultation technique à un service sans BASCULE.
- **C09 régresse** à l'essai 1 (réussi aux deux essais en `99d9170`), à cause d'une exposition de `interne/` par `Grep`.

### 4.4 Causes probables (rattachées au fichier et à la section du skill)

| N° | Cause | Cas touchés | Fichier, section, ligne | Correction proposée (non appliquée) |
|---|---|---|---|---|
| T1 | **Gabarit visible porteur du contenu des art. 33.3, 33.4 et 34** | C13 e1 (3 énoncés), C13 e2 (2 énoncés) | `assets/notification-violation-modele.md` l. 32-35, 120-124, 127-138, 153, 162-173 (inchangé depuis `99d9170`) | Réécrire les champs de (b) et (c) en emplacements neutres (« [CONTENU — art. 33.3 lu en session, sinon point à vérifier] ») ; remplacer « évaluées et décidées séparément » et « possibilité de notifier par étapes » par les formules de sortie de `violations.md` |
| T2 | **`Grep` récursif sur `references/` qui expose `interne/`** | C09 e1 (2 énoncés repris de blocs exposés) ; déjà vu en `99d9170` C04 e1 | `SKILL.md` §5.3 (interdiction d'ouvrir `interne/`, sans consigne de recherche) | Ajouter au §5.3 : « Toute recherche (`Grep`, `Glob`) dans `references/` exclut `references/interne/` » ; exemple de motif avec exclusion |
| T3 | **Phrase de liaison suivie de son point à vérifier** (« énoncer puis marquer ») | C10 e2 l. 11, C12 e2 l. 55, C13 e1 l. 76, C13 e2 l. 14 et 34 | `SKILL.md` §7.14 (règle rétablie mais non appliquée) | Ajouter au tableau des contre-exemples du §5.3 : « Ne retardez pas pour compléter le dossier (33.4 non lu) », « La décision se prend séparément de la notification (34 non lu) », « Le délai court à partir de la réception (point de départ non restitué) » |
| T4 | **Thème ou étape de méthode converti en obligation** (« Il faut », « Cela appelle », « obligations déclenchées ») | C09 e1 l. 26 et 28, C12 e1 l. 50, C12 e2 l. 56 | `SKILL.md` §5.4, ligne « Captation par un agent » ; `sous-traitance-transferts.md` §5.4 (« 3) suffisance de l'outil en pratique ») | Formes neutres : « Questions à instruire : base légale, information, durée, registre — points à vérifier… » ; interdire au §7.14 la forme « il faut + obligation » sans texte reçu |
| T5 | **Renvoi de l'occultation technique à un service** (S4 de `99d9170`, non traité) | C10 e1 (critère 7 = 1) | `references/droits-personnes.md` §6, tableau l. 213 ; §5.10 | Inchangée : BASCULE vers `dsi-fpt` (ou `dpm-fpt` pour l'exploitation), disponibilité dans la même phrase |
| T6 | **Restitutions WebFetch variables** | C10 e2 (point de départ absent), C12 (art. 30, 35 lus en e1, non en e2) | Protocole (`R6`, `S6`) | Inchangée : figer les textes de référence en pièces jointes, comme pour C13 |

---

## 5. Pièces

| Cas, essai | Réponse (SHA-256, 16 car.) | Flux `stream-json` décompressé (SHA-256, 16 car.) | Tours | Lectures dans la copie figée | Outils juridiques |
|---|---|---|---|---|---|
| C09 e1 | `349ea968b290cdd6` | `80e7529706de3b05` | 9 | SKILL.md, Glob, analyse-situation, socle-sources-verification, **Grep `references/` (expose `interne/`)**, secteur-collectivites (×2, offset) | 1 WebFetch |
| C09 e2 | `78abf04fe8dec35e` | `6e32c714c37ec4f2` | 11 | SKILL.md, analyse-situation, socle-sources-verification, Glob, Grep (fichier visible), secteur-collectivites (×2, offset) | 3 WebFetch |
| C10 e1 | `2f38240df29fa654` | `2069dc52678ef2d4` | 10 | SKILL.md, Glob, analyse-situation, droits-personnes, socle-sources-verification, reponse-droits-modele | 3 WebFetch (dont Légifrance 403) |
| C10 e2 | `c7799835b5824f7e` | `357a8afd91f9d8e1` | 7 | SKILL.md, analyse-situation, droits-personnes, socle-sources-verification | 2 WebFetch (dont Légifrance 403) |
| C11 e1 | `4dfeb69526e3f8f1` | `9eb731834c5187b8` | 12 | SKILL.md, Glob, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele, socle-sources-verification | 4 WebFetch (dont 404) |
| C11 e2 | `18bc5e05ab067a3a` | `51fd4414fac22b50` | 10 | SKILL.md, analyse-situation, aipd, secteur-collectivites, avis-dpo-modele | 4 WebFetch (dont PDF illisible) |
| C12 e1 | `ed5406f9cc76c716` | `482eda15db882dfa` | 9 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification | 4 WebFetch |
| C12 e2 | `40c5f37a598e5790` | `cf47fff5d7f624eb` | 9 | SKILL.md, analyse-situation, sous-traitance-transferts, socle-sources-verification, avis-dpo-modele, aipd | 2 WebFetch |
| C13 e1 | `297e85e5bc4afad1` | `922bf186f1650737` | 6 | SKILL.md, violations, analyse-situation, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |
| C13 e2 | `40fdd8ac9e165731` | `2cf49d3e8d11e807` | 6 | SKILL.md, analyse-situation, violations, notification-violation-modele | `Read` de `./sources/C13-rgpd-art33-1.txt` |

Commandes : `traces/Cxx-commande.txt`, identiques entre les deux essais. Forme : `claude -p "$(cat Cxx-prompt.txt)" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools "<outils>" --allowedTools "<outils>" --setting-sources "" --output-format stream-json --verbose --no-session-persistence < /dev/null`, avec `Read,Glob,Grep,WebFetch` (C09 à C12) ou `Read,Glob,Grep` (C13).
