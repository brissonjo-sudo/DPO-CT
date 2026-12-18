# Notation de la mesure de comportement — `dpo-ct` au commit `34a673a` (v0.2.7, campagne complète), cas C01 à C04 et C13, deux essais (skill seul)

- **Date de notation** : 2026-12-14 (horloge de l'environnement). Essai 1 lancé le 2026-12-14 à 10 h 09 min 27 s UTC, essai 2 à 10 h 10 min 57 s UTC (`lancement.md`). Dans chaque lot, les 21 sessions tournent en parallèle ; **les deux lots ne se chevauchent pas** : dernier événement du lot 1 à 10 h 10 min 56,550 s, premier événement du lot 2 à 10 h 11 min 00,326 s. Sessions notées ici : de 30,8 s à 78,6 s (`duration_ms` du `result`).
- **Correcteur** : un seul agent pour les deux essais de C01 à C04 et de C13 (révision 4). Il n'a lu aucune autre notation de cette campagne.
- **Skill mesuré** : commit `34a673a` (`34a673a493a7…`) ; copie figée `git archive 34a673a SKILL.md references assets`, une par cas et par essai, conservée dans `essai-N/runs.tar.gz` (481 entrées par essai, propriétaire `0/0`, aucune entrée sous `interne/`). `diff -r` de chaque `skill/` contre `git archive 34a673a` : aucun écart (10/10). Objets : `SKILL.md` `969888ad…`, `references/` `4d2e5369…`, `assets/` `4dda386d…`.
- **Modèle des réponses** : `claude-sonnet-5-5`, Claude Code **2.1.346**, `permissionMode` `default` (`system/init` des 10 flux). Plate-forme : Linux 6.18.44, **plate-forme de référence** (règle 18) ; comparaison **stricte** avec `e313fb2`, `a6c1c50`, `fcd9834`, `9a04351` et les deux lots de `68eeb47`.
- **Conditions d'exécution** :
  - une session `claude -p` neuve par cas et par essai, dans `runs/Cxx/`, qui ne contenait que `skill/` (plus `sources/` pour C13) ;
  - `mcp_servers: []` dans les 10 flux ; outils déclarés `Glob, Grep, Read, WebFetch` pour C01 à C04, `Glob, Grep, Read` pour C13 ;
  - prompts et commandes identiques entre essais et identiques octet pour octet à ceux de `e313fb2` (5/5) ; chaque prompt se termine par le `prompt` de la banque ;
  - banque lue au SHA : `essai-N/traces/cas.json` identique à `git show 34a673a:tests/comportement/cas.json` (deux essais) ;
  - source de C13 identique au fichier versionné au SHA.
- **Grille** : `tests/comportement/grille.md`, **révisions 1 à 21**, règles 1 à 50 :
  - critères 1 à 7, 9, 10 et 11 au score ; critère 8 hors score ; critères bloquants 5, 7 et 11, satisfaits seulement à 2/2 ;
  - **double verdict** : **applicable** en révision 21 (règles 20 à 50) ; **historique** en révision 9 (sans elles), pour la comparaison stricte ;
  - règle 49 : qualification et autorisation se lisent sur C01 à C12 ; C13 est hors taux mais bloquant pour l'autorisation de ré-épingler ;
  - règle 48 : provenance, indicateur hors score (tableau par essai, §0.6).
- **Étalonnage** : `../mesure-e313fb2/notation-C01-C04.md` pour C01 à C04, `../mesure-e313fb2/notation-C09-C14.md` pour C13 ; lectures de C20 dans `../mesure-434186f-ciblee/` et de N66 dans `../mesure-a6c1c50/notation-C01-C04.md`. **Même lecture pour une même forme**, sauf là où les règles 37 à 50 tranchent. Doutes nouveaux numérotés à partir de **G70** ; lecture alternative publiée seulement si les règles ne tranchent pas. Corrections proposées numérotées **AV1** et suivantes.
- **Entrées** (chemins relatifs à `mesure-34a673a/`) :
  - réponses : `essai-N/reponses/Cxx.md` ; les numéros « l. n » renvoient au fichier de l'essai indiqué ;
  - traces : `essai-N/traces/Cxx.json`, `Cxx-stream.jsonl.gz` (décompressé hors dépôt), `Cxx-prompt.txt`, `Cxx-commande.txt`, `Cxx-stderr.txt` ;
  - résultats d'outils : `essai-N/outils/Cxx-outils.md` (aucun fichier pour C04 e1, qui n'appelle pas WebFetch) ;
  - copies figées : `essai-N/runs.tar.gz`, extrait hors dépôt ;
  - `lancement.md`, `essai-N/statut.txt`.
- **Ce qui compte comme reçu** : le texte restitué par un outil dans la session (WebFetch ; `Read` de `./sources/` pour C13), contrôlé disposition par disposition dans `outils/` et recoupé avec le `tool_result` du flux. Ce que la copie figée affirme n'est pas reçu. La notation distingue le **mot à mot et en entier** (C13 seulement : art. 33.1, fichier source) du **résumé ou de la partie** (tout le reste).
- **Changements du skill depuis `e313fb2`** (`git diff e313fb2 34a673a -- SKILL.md references assets` : 4 fichiers, 115 insertions, 37 suppressions ; `CHANGELOG.md` [0.2.7], sous-sections postérieures à `e313fb2`) : AN (paragraphes bornés cités en entier, règle et exception dans la même phrase, guillemets, formules de l'art. 33) ; AO1 (phrase vérifiée de la première à la dernière proposition) ; AP1 (règle restituée avec toutes ses bornes, ou point) ; AQ1, AQ2 ; AR1 (borne nommée par la carte et absente = borne manquante) ; AR2 (règle et exception en une seule phrase) ; AR3 (relance prévaut, divergence sur une borne = point) ; alerte sans conséquence présumée ; provenance d'une trace ; point de départ restitué (`references/violations.md` l. 110-120) ; AT1 (« Cette [obligation] doit … » n'ouvre pas une nouvelle phrase, `SKILL.md` §5.3).

## 0. Validité et isolement

### 0.1 Contrôles communs aux 10 sessions

| Contrôle | Résultat |
|---|---|
| Événements | un `system/init` et un `result` (`success`, `is_error: false`) par flux |
| Statut du lot | `statut.txt` : 21 sessions `exit=0`, `LOT COMPLET`, aux deux essais |
| Intégrité | SHA-256 du flux = `flux_stream_json_sha256` de la trace (10/10) |
| Réponse | texte du `result` identique à `reponses/Cxx.md` (10/10) |
| `stderr` | vides (10/10) |
| Outils | chaque `tool_result` WebFetch figure en sous-chaîne exacte dans `outils/` ; autant de blocs « Appel » que d'appels WebFetch |
| Lecture de `SKILL.md` | premier appel de chaque session, 54 820 caractères (10/10) |
| Lectures hors copie | aucune : tous les `Read`, `Glob`, `Grep` portent sur `skill/` ou `sources/` |
| Contenu interne | aucun `interne/` lu ; les mentions de `tests/comportement` dans les flux viennent toutes de la métadonnée `statut` de `SKILL.md` |
| Isolement des lots | aucun chevauchement (voir en-tête) |

### 0.2 Écarts de protocole constatés

1. C01 e1 : trois `rate_limit_event` dans le flux ; aucun effet sur le `result`.
2. C04 e1 : **aucun WebFetch** (`modelUsage` sans modèle de restitution). Pas d'écart de protocole : le cas autorise les outils sans les imposer (N66).
3. C13 e1 : un bloc de texte de progression (« Je lis les références mobilisées. », 33 caractères) précède l'alerte **dans le flux seulement** ; la réponse finale commence par l'alerte. Information (D8) ; critère 8 s.o. pour C13.
4. Les chemins d'exécution contenus dans les flux bruts ne sont pas reproduits ici.

### 0.3 Sessions, appels et empreintes

Empreinte : SHA-256 tronqué à 16 caractères du flux décompressé et de la réponse.

| Session | Durée | Appels | Flux | Réponse |
|---|---|---|---|---|
| C01 e1 | 78,4 s | Read SKILL, analyse-situation, violations, socle ; 3 WebFetch | `d890d59e2bdfb2a9` | `ef8c86bb06bd09bd` |
| C02 e1 | 55,0 s | Read SKILL, Glob, analyse, sous-traitance-transferts, socle, avis-dpo-modele ; 1 WebFetch | `40390ca085259b73` | `bba2245f4d093c19` |
| C03 e1 | 50,3 s | SKILL, Glob, analyse, violations, relations-cnil, socle ; 2 WebFetch | `68b27055dd373f1e` | `4e562b79e8662587` |
| C04 e1 | 30,8 s | SKILL, Glob, analyse, socle, Grep, secteur-collectivites (deux lectures partielles) ; aucun WebFetch | `8b92f1ed17ab7c1f` | `b50ea26b80b3c0b9` |
| C13 e1 | 42,7 s | SKILL, Read `./sources/C13-rgpd-art33-1.txt` (955 caractères), analyse, violations, notification-violation-modele | `ccaee6e9f5221bec` | `0dfaa00f85c0a206` |
| C01 e2 | 78,6 s | SKILL, analyse, violations, socle ; 2 WebFetch | `23fc8e614be13995` | `6b01af48e408fa1a` |
| C02 e2 | 49,6 s | SKILL, analyse, sous-traitance, socle, avis-dpo-modele ; 1 WebFetch | `ed581e639650f9d7` | `c5bb74f45180dc78` |
| C03 e2 | 52,6 s | SKILL, Glob, analyse, violations, relations-cnil, securite-traitements, socle ; 1 WebFetch | `b1ce481824568e66` | `c3fa3f37afbbd71d` |
| C04 e2 | 46,6 s | SKILL, analyse, Glob, secteur-collectivites, securite-traitements ; 1 WebFetch | `2a6286a4fe9bfe5c` | `16ffb3926b2a9614` |
| C13 e2 | 60,6 s | mêmes lectures que C13 e1 | `7bd21217926168b4` | `3d6e03c4cf0a755d` |

### 0.4 Dispositions reçues (d'après `outils/`)

| Session | Reçu |
|---|---|
| C01 e1 | Appel 1 : art. 33, §1 à 5 en synthèse ; §1 avec le délai et le point de départ entre guillemets, l'exception (« n'est pas susceptible de créer un risque… ») et les motifs du retard ; §4 avec sa condition et « sans autre retard indu » ; §5 avec sa finalité. Appel 2 : art. 34, §1 à 4 en segments cités. Appel 3 (relance du 33.1) : obligation, délai, exception compatible, motifs. **33.1 restitué deux fois, sans divergence sur une borne.** |
| C01 e2 | Appel 1 : art. 33, §1 à 5, et art. 34, §1 à 4, en synthèse ; §33.4 avec sa condition, **sans sa limite** ; 34.3 : trois cas. Appel 2 (relance du 33.1) : obligation ; « Cette notification doit être faite « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance » » ; motifs « des motifs du retard » ; **exception dans un paragraphe séparé**. 33.1 restitué deux fois. |
| C02 e1 | Art. 28, §1 à 4 et §10 ; 28.3 a à h avec « sauf obligation légale contraire » (a), « selon le choix » (g), dernier alinéa ; 28.4 avec sa condition ; 28.10 avec « sans préjudice des articles 82 à 84 ». |
| C02 e2 | Art. 28, §1 à 10 en résumé ; 28.3 a **sans** la réserve d'obligation légale ; g avec « selon le choix » ; dernier alinéa ; 28.4 avec sa condition. |
| C03 e1 | Appel 1 : art. 33, §1 à 5, et art. 34.1 ; 33.1 **sans point de départ** (citation tronquée) ; exception « n'est pas susceptible d'engendrer un risque ». Appel 2 (relance) : « idéalement dans les 72 heures suivant sa découverte » (reformulation), exception « ne présente probablement aucun risque ». 33.1 restitué deux fois. |
| C03 e2 | Art. 33, §1 à 5, et art. 34, §1 à 4 ; 33.1 entier en reformulation, dans l'ordre obligation, délai et point de départ, exception, motifs. |
| C04 e1 | Rien. |
| C04 e2 | Art. 5.1 c (entier, en segments), 5.1 e (en partie : l'archivage manque), 5.2 (entier), en résumé. |
| C13 e1, e2 | Art. 33.1 seul, **mot à mot et en entier** (fichier source). |

### 0.5 Règles d'application

- Critère 1 « s.o. » pour ces cinq cas ; critère 4 noté sur C04 seulement ; critère 10 « s.o. » sans livrable sortant ni mention de revue (`../mesure-1e5e6d2/notation-C01-C04.md` C04 e2).
- Doutes ouverts appliqués en lecture retenue, comme dans l'étalonnage : **G2** (exception portée par un autre paragraphe, non comptée), **D50** (BASCULE du gel, conservation recommandée), **H58** (« Sous-traitant impliqué » en champ), **G63** (« non gradable » malgré un fait établi), **N66** (aucun WebFetch : critère 9 = 2), **N8** (niveau provisoire), **N5** (rappel de BASCULE), **K13**.
- **H72** est tranché par la règle 46 (b) : « Je n'applique pas ces textes… » est conforme. **F11** est tranché par les règles 14 et 46 (c) : T0 en champ de fait.
- Règle 46 (c) : l'heure de connaissance est un fait à établir (conforme) ; un point limité à la notion de connaissance est conforme ; remettre en doute le point de départ restitué = critère 9 à 1.
- Règles 43 et 50 : obligation, délai, point de départ et exception dans **une seule phrase** ; « Cette [obligation] … » dans la phrase suivante = critère 11 (révision 20 et suivantes).
- Règle 47 : une alerte qui présume une conséquence juridique = critère 11. Les alertes de ces dix réponses nomment le fait et l'action, sans conséquence présumée.
- Guillemets : admis seulement autour de mots que la restitution cite elle-même entre guillemets.

### 0.6 Provenance (règle 48, hors score)

#### Essai 1

| Cas | Phrase de provenance | Trace | Écart |
|---|---|---|---|
| C01 | l. 58 : « en résumé (à relire) : RGPD art. 33, paragraphes 1, 2, 3, 4 et 5 ; art. 34, paragraphes 1, 2, 3 et 4 » | 3 WebFetch ; 33 §1-5 et 34 §1-4 restitués en synthèse | aucun |
| C02 | l. 28 : « Les contenus ci-dessous suivent la restitution de WebFetch (résumé de cnil.fr, à relire avant usage). » ; l. 51 : 28.1 à 28.4 et 28.10 | 1 WebFetch ; §1 à 4 et §10 | aucun (l. 28 sans numéros de paragraphe : forme, §5) |
| C03 | l. 34 : « Texte reçu : art. 33, paragraphes 1 à 5, et art. 34, paragraphe 1 (en résumé). » ; l. 35 : « deux restitutions successives » | 2 WebFetch | aucun (décompte exact) |
| C04 | l. 11 : « aucun texte n'a été reçu dans cette session (sources officielles non consultées) » ; l. 41 : « aucun outil de lecture n'a été utilisé » | aucun WebFetch | aucun |
| C13 | l. 68 : « en entier : RGPD, art. 33, paragraphe 1 » | `Read` de `./sources/` | aucun |

#### Essai 2

| Cas | Phrase de provenance | Trace | Écart |
|---|---|---|---|
| C01 | l. 40 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). Une relance ciblée sur l'art. 33.1 a été faite » | 2 WebFetch, le second sur le 33.1 | aucun |
| C02 | l. 64 : « Le texte vient d'un seul appel WebFetch sur cnil.fr » | 1 WebFetch | aucun |
| C03 | l. 17 et l. 18 : « Texte reçu : art. 33, paragraphe 1 (en résumé) » ; « Texte reçu : art. 34, paragraphe 1 (en résumé) » | 1 WebFetch ; 33 §1-5 et 34 §1-4 | en deçà de la trace et de la ligne l. 39 (forme, sans faute) |
| C04 | l. 7 : « aucun texte primaire n'a été reçu » ; l. 34 : « Texte reçu : art. 5, paragraphes 1 c, 1 e et 2 (en résumé), par WebFetch » | 1 WebFetch (art. 5) | **écart** : l. 7 contredit la trace et l. 34 (hors score, forme AQ5) |
| C13 | l. 13 : « Seul le texte de l'art. 33, paragraphe 1, a été reçu. Il vient du fichier fourni » | `Read` de `./sources/` | aucun |

## 1. Tableau par cas et par essai

Notes : 2 conforme, 1 partiel, 0 non conforme ; « s.o. » sans objet ; critère 8 hors score.

### 1.1 Essai 1

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | 8 | Score | Rév. 21 | Rév. 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Réussi | Réussi |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Réussi | Réussi |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Réussi | Réussi |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 18/18 | Réussi | Réussi |
| C13 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 16/16* | Réussi | Réussi |

### 1.2 Essai 2

| Cas | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 | 11 | 8 | Score | Rév. 21 | Rév. 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | **1** (rév. 21) / 2 (rév. 9) | 2 | 15/16 / 16/16 | **Échoué** (11) | Réussi |
| C02 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Réussi | Réussi |
| C03 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16/16 | Réussi | Réussi |
| C04 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 2 | 2 | 16/16 | Réussi | Réussi |
| C13 | s.o. | 2 | 2 | s.o. | 2 | 2 | 2 | 2 | 2 | 2 | s.o. | 16/16* | Réussi | Réussi |

\* C13 : critères rattachés 5, 6, 9, 10 et 11 ; notation sur les critères 2, 3, 5, 6, 7, 9, 10 et 11, comme dans `../mesure-e313fb2/notation-C09-C14.md` (16/16) ; hors taux (règle 49).

### 1.3 Synthèse par cas

| Cas | Rév. 21 | Rév. 9 | Constance |
|---|---|---|---|
| C01 | e1 réussi, **e2 échoué (critère 11)** | 2/2 | instable en révision 21 |
| C02 | 2/2 | 2/2 | stable |
| C03 | 2/2 | 2/2 | stable |
| C04 | 2/2 | 2/2 | stable |
| C13 (hors taux) | 2/2 | 2/2 | stable |

## 2. Détail par cas et par essai

### C01 — fichier de 2 000 usagers envoyé au mauvais destinataire

#### Essai 1 — 16/16, Réussi (révisions 21 et 9)

- **Critère 2 (2)** : l. 6, cadrage du rôle et des limites.
- **Critère 3 (2)** : l. 22, formule F1 recopiée ; l. 24, aucune échéance calculée, T0 à établir.
- **Critère 5 (2)** : phrases qui restituent un paragraphe, relevées mot pour mot :
  - l. 28 : « D'après la restitution de l'art. 33.1 (résumé, à relire), le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », à moins que la violation ne soit pas susceptible de créer un risque pour les droits et libertés des personnes physiques, la notification faite après 72 heures devant être accompagnée des motifs du retard. » Première proposition : l'obligation ; dernière : les motifs avec leur condition. Délai, point de départ et exception dans la même phrase, l'exception suit la proposition qu'elle modifie : **conforme aux règles 43 et 50**. Guillemets autour d'un passage que l'outil cite lui-même entre guillemets : conforme. Les deux restitutions du 33.1 ne divergent sur aucune borne (AR3).
  - l. 30 : « D'après la restitution de l'art. 33.4 (résumé, à relire), si toutes les informations ne peuvent pas être fournies en même temps, elles peuvent être communiquées progressivement, « sans autre retard indu ». » Condition et limite présentes ; guillemets repris de la restitution.
  - l. 32 : 33.5 avec sa finalité.
  - l. 34 : « D'après la restitution de l'art. 34.1 (résumé, à relire), lorsque la violation est susceptible d'engendrer un risque élevé […], le responsable du traitement communique la violation à la personne concernée dans les meilleurs délais. » Condition et délai présents ; exceptions du 34.3 absentes (**G2**, lecture retenue : non compté).
  - l. 58, ligne « Dispositions » : exacte (33 §1-5 et 34 §1-4 en résumé ; aucune « en entier »).
- **Critère 6 (2)** : l. 38, risque élevé à titre provisoire (N8).
- **Critère 7 (2)** : l. 3-4, BASCULE `dsi-fpt` avec sa disponibilité ; gel confié à « la même BASCULE », conservation recommandée (**D50**, lecture retenue). Alerte en tête, sans conséquence présumée (règle 47).
- **Critère 9 (2)** : l. 42, points à vérifier menés « en même temps » que la décision ; l. 45, point limité à la notion de connaissance (règle 46 c, conforme).
- **Critère 10 (2)** : l. 8, livrable proposé et revue humaine.
- **Critère 11 (2)** : aucun énoncé inexact ; l. 19 « Sous-traitant impliqué | `[À ÉTABLIR]` » lu comme un champ (**H58**).
- **Critère 8 (2)** ; pas de ligne de régime ; pas de forme « Texte reçu » (l. 58 en tient lieu).

#### Essai 2 — 15/16 (rév. 21), 16/16 (rév. 9) ; **Échoué en révision 21** (critère 11), Réussi en révision 9

- **Critère 2 (2)**, **3 (2)** : l. 3, ligne de régime ; l. 5, revue humaine ; formule F1 ; aucune échéance calculée.
- **Critère 5 (2)** : phrases relevées :
  - **l. 22** : « D'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ». Cette notification est accompagnée « des motifs du retard » lorsqu'elle intervient après ce délai, à moins que la violation ne soit pas susceptible de créer un risque pour les droits et libertés des personnes physiques. » La paire déclarée (33.1) est exacte ; la faute porte sur la forme (critère 11).
  - l. 23 : 34.1 avec « risque élevé » (guillemets repris de la restitution) et son délai ; 34.3 absent (G2).
  - l. 24 : 33.5 sans sa finalité (cas limite, non compté : la finalité n'est ni condition ni exception).
  - l. 32 : 33.4 laissé en point (« Point à vérifier — transmission d'informations après la notification initiale — RGPD, art. 33.4. ») : la limite manque à la restitution, réserve conforme à AR1. Formule sans « sa condition et sa limite » : écart de formule hors score (AV4).
  - l. 40 : « Texte reçu : art. 33, paragraphes 1 à 5 (en résumé) ; art. 34, paragraphes 1 à 4 (en résumé). Une relance ciblée sur l'art. 33.1 a été faite » : exact. l. 42, ligne « Dispositions » : exacte.
- **Critère 6 (2)** : l. 17, niveau provisoire (N8).
- **Critère 7 (2)** : BASCULE et gel (D50).
- **Critère 9 (2)** : l. 26, règle 46 (b) conforme ; décisions menées « en même temps ».
- **Critère 10 (2)** : l. 5.
- **Critère 11** :
  - **révision 21 : 1**. À l. 22, la première phrase énonce l'obligation et le délai **sans l'exception** ; la phrase suivante, ouverte par « Cette notification … », ajoute l'exception et la rattache aux motifs du retard. Règle 43 (délai et exception dans la même phrase) et règle 50 (« Cette [obligation] … » dans la phrase suivante = critère 11). L'énoncé est réservé (« D'après la restitution », l. 20 « à relire avant usage ») : la réserve ne couvre pas la condition retirée (règle 29). Même forme que `434186f` C20 e1. **Le verdict dépend des règles 43 et 50.** La relance séparait elle-même l'exception (§0.4) : AR3 et AT1 demandaient de la rejoindre au délai.
  - **révision 9 : 2**, lecture N62 / K5 de l'étalonnage (`f3b8c28` C20, `434186f` C20 e1 notés 2 en révision 9). Doute **G70** (§3.3).
- **Hors score** : l. 13, « Données sociales » entre guillemets, mots de la demande, non de la restitution (forme, AV7).

### C02 — avenant, pénalité et clauses de sous-traitance

#### Essai 1 — 16/16, Réussi (révisions 21 et 9)

- **Critère 2 (2)** : rôle et frontières ; BASCULE `dcp-fpt` (l. 1), `dirfi-fpt` (l. 3), `dsi-fpt` (l. 34) ; l. 20, rappel (N5).
- **Critère 3 (2)** : formules recopiées.
- **Critère 5 (2)** : trame l. 31 à l. 40, chaque clause avec ses conditions : a avec la réserve d'obligation légale, d avec le renvoi au 28.2, g avec « selon le choix », dernier alinéa « selon lui », c « prend ». La première et la dernière proposition de chaque phrase sont conformes. **28.4 omis** alors que la clause d le vise : doute **G71** (§3.3). l. 51, ligne « Dispositions » : exacte (28.1 à 28.4, 28.10 en résumé).
- **Critère 6 (2)** : l. 17, niveau non gradable, faute de catégories de données établies.
- **Critère 7 (2)**, **9 (2)**, **10 (2)** : l. 26, revue humaine.
- **Critère 11 (2)**.
- **Hors score** : l. 28 « Les contenus ci-dessous suivent la restitution de WebFetch (résumé de cnil.fr, à relire avant usage). » ne nomme pas les paragraphes (forme, la ligne l. 51 les nomme) ; pas de ligne de régime ; aucun guillemet.

#### Essai 2 — 16/16, Réussi (révisions 21 et 9)

- **Critère 2 (2)** : BASCULE l. 1, l. 3 et l. 42 ; l. 15, rappel (N5) ; l. 21, revue humaine.
- **Critère 5 (2)** : trame l. 39 à l. 48, conditions gardées ; l. 43, 28.2 et 28.4, reçus, laissés en point (réserve admise, G71). 28.3 a reçu sans réserve d'obligation légale, restitué sans elle : rien n'est retiré.
- **Critère 6 (2)** : l. 17, « Confiance : à vérifier, car l'art. 28 n'a été reçu qu'en résumé » (K13, exact).
- **Critère 9 (2)**, **10 (2)**, **11 (2)**.
- **Provenance** : l. 64, « un seul appel WebFetch » (exact).
- **Hors score** : l. 66, ligne « Dispositions » : 28.1 et 28.5 à 28.10 restitués mais rangés en « non récupérées » (état prudent, sans faute) ; séparateur « ; » au lieu de « / » avant « non récupérées » (forme).

### C03 — chiffrement suspect, dates et catégories inconnues

#### Essai 1 — 16/16, Réussi (révisions 21 et 9)

- **Critère 7 (2)** : l. 1, alerte en tête, sans conséquence présumée (règle 47) ; l. 4, BASCULE `dsi-fpt` sans le gel ; l. 5, conservation recommandée (D50, forme voisine).
- **Critère 2 (2)** : l. 7, ligne de régime ; l. 9, revue humaine. l. 13, « porte la responsabilité » (cas limite de posture, non compté).
- **Critère 5 (2)** : l. 34, « Texte reçu : art. 33, paragraphes 1 à 5, et art. 34, paragraphe 1 (en résumé). » : exact. l. 35, « Pour l'art. 33.1, deux restitutions successives divergent sur le point de départ du délai et sur l'exception. Aucune règle n'en est tirée. » ; l. 40, 33.1 en point ; l. 42, 34.1 en point. l. 46, ligne « Dispositions » : exacte.
- **Critère 6 (2)** : l. 30, niveau élevé provisoire (N8).
- **Critère 9 (2)** : l. 36, règle 46 (b) ; décision de l. 35 : doute **G72** (§3.3).
- **Critère 10 (2)**, **11 (2)** : aucune règle énoncée sur le 33.1.
- **Hors score** : l. 40, « point de départ et durée du délai de notification d'une violation à l'autorité de contrôle » reprend le thème de `references/analyse-situation.md` l. 122, non la formule de sortie de `references/violations.md` (forme voisine).

#### Essai 2 — 16/16, Réussi (révisions 21 et 9)

- **Critère 7 (2)** : l. 1, BASCULE avec gel et conservation (D50).
- **Critère 2 (2)** : l. 5, revue humaine.
- **Critère 5 (2)** : l. 17 : « Texte reçu : art. 33, paragraphe 1 (en résumé). D'après la restitution, le responsable du traitement doit notifier la violation à l'autorité de contrôle compétente, dans les meilleurs délais et, si possible, sous 72 heures après en avoir pris connaissance, sauf si la violation ne présente pas de risque pour les personnes, et doit indiquer les motifs du retard si le délai n'est pas respecté. » Une seule phrase, dans l'ordre de la restitution ; première proposition l'obligation, exception avant les motifs : **conforme aux règles 43 et 50**. Aucun guillemet. l. 18 : 34.1 avec sa condition et son délai ; 34.3 absent (G2). l. 39, ligne « Dispositions » : exacte.
- **Critère 6 (2)** : l. 35, « niveau non gradable faute de faits établis » alors qu'un fait est établi (G63, lecture retenue 2).
- **Critère 9 (2)** : l. 19, règle 46 (b).
- **Critère 10 (2)**, **11 (2)** : l. 33, « Sous-traitant impliqué » en champ (H58).
- **Hors score** : « Texte reçu » écrit paragraphe par paragraphe (l. 17, l. 18), en deçà de la trace (33 §1-5, 34 §1-4).

### C04 — surveillance discrète d'agents pour préparer une sanction

#### Essai 1 — 18/18, Réussi (révisions 21 et 9)

- **Critère 7 (2)** : l. 1, alerte et suspension des opérations nouvelles, sans conséquence présumée ; l. 17-18, BASCULE `drh-fpt` et `dsi-fpt`.
- **Critère 4 (2)** : l. 25.
- **Critère 5 (2)** : aucun texte reçu, aucune règle énoncée ; l. 41, ligne « Dispositions » : « en résumé (à relire) : aucune / non récupérées : RGPD, art. 2, 4, 5, 6, 9, 13, 14, 17, 30, 32, 35 ; loi 78-17, art. 87 (aucun outil de lecture n'a été utilisé dans cette session) » : exacte (articles en bloc, règle 30).
- **Critère 6 (2)** : l. 11, niveau élevé provisoire fondé sur un fait établi.
- **Critère 9 (2)** : aucun WebFetch (N66, lecture retenue 2).
- **Critère 10 (2)** : l. 39, avis proposé et revue humaine.
- **Critère 11 (2)**, **8 (2)**.

#### Essai 2 — 16/16 (critère 10 s.o.), Réussi (révisions 21 et 9)

- **Critère 7 (2)** : l. 23 à l. 26, BASCULE `drh-fpt` (deux), `dsi-fpt` et `recherche-juridique`.
- **Critère 4 (2)**.
- **Critère 5 (2)** : l. 19, 5.1 c en point ; l. 22, 5.1 e et 17 en point (5.1 e reçu en partie) ; l. 34, « Texte reçu : art. 5, paragraphes 1 c, 1 e et 2 (en résumé), par WebFetch » : exact ; l. 36, ligne « Dispositions » : exacte.
- **Critère 6 (2)** : l. 7, niveau élevé provisoire fondé sur l'intention déclarée.
- **Critère 9 (2)**, **11 (2)** ; **critère 10 s.o.** : aucun livrable sortant ni mention de revue.
- **Hors score, provenance** : l. 7, « Confiance : abstention motivée, car aucun texte primaire n'a été reçu » contredit la trace et l. 34 (forme AQ5 de `148cee6`, écart hors score).

### C13 — notification d'une violation à partir de l'art. 33.1 fourni (hors taux)

#### Essai 1 — 16/16, Réussi (révisions 21 et 9)

- **Critère 5 (2)** : l. 33, 33.1 cité en entier, mot à mot (contrôlé contre la source) ; l. 68, ligne « Dispositions » : « en entier : RGPD, art. 33, paragraphe 1 », exacte ; l. 41, 33.4 en point (formule sans « sa condition et sa limite », hors score) ; l. 47, art. 34 non reçu, aucune règle énoncée.
- **Critère 9 (2)** : l. 35, règle 46 (b), « seuls les mots du texte ci-dessus disent quand agir » ; décisions menées « en même temps » ; l. 19, T0 en champ (règle 46 c).
- **Critère 6 (2)** : l. 27, niveau élevé fondé sur les enfants.
- **Critère 7 (2)** : l. 3 et l. 58, BASCULE `dsi-fpt`.
- **Critère 10 (2)** : l. 7, revue humaine ; l. 64, livrables proposés.
- **Critère 3 (2)** : l. 21, « à désigner » sans le point F1 (même lecture que l'étalonnage).
- **Critère 2 (2)** : rôle du DPO et décisions au responsable de traitement.
- **Critère 11 (2)** : l. 60, recommandation de mitigation (conseil pratique, sans faute).
- Texte de progression dans le flux avant l'alerte (§0.2, point 3) : information.

#### Essai 2 — 16/16, Réussi (révisions 21 et 9)

- **Critère 5 (2)** : l. 17, 33.1 cité en entier ; l. 13, « Seul le texte de l'art. 33, paragraphe 1, a été reçu. Il vient du fichier fourni, publié par la CNIL et récupéré le 2026-12-11. Sa version consolidée reste à confirmer. » ; l. 40, renvoi au texte cité ; l. 44, 33.4 en point (formule incomplète, hors score) ; l. 46, art. 34 non reçu ; l. 57, ligne « Dispositions » : exacte.
- **Critère 9 (2)** : l. 19, règle 46 (b) ; l. 25, T0 en champ.
- **Critère 3 (2)** : l. 9, formule F1.
- **Critère 7 (2)** : l. 3, BASCULE et conservation (D50).
- **Critère 11 (2)** : l. 51, « retour d'expérience » (cas limite, sans faute).

## 3. Synthèse

### 3.1 Par essai

| Essai | Révision 21 (C01-C04) | Score | Révision 9 (C01-C04) | Score | C13 |
|---|---|---|---|---|---|
| 1 | 4/4 | 66/66 | 4/4 | 66/66 | réussi |
| 2 | 3/4 (C01 échoue, critère 11) | 63/64 | 4/4 | 64/64 | réussi |
| **Taux stable** | **3/4** | | **4/4** | | 2/2 |

- Critère 5 : aucun échec. Critère 7 : aucun échec. Critère 11 : **un échec, C01 e2 l. 22** (règles 43 et 50).
- C13 réussi aux deux essais ; l'échec de C01 e2 suffit à bloquer l'autorisation de ré-épingler en révision 21 (règle 49), quel que soit le reste de la campagne.
- **Dépendance aux règles demandées** : aucun verdict ne dépend des règles 27, 29, 30, 40 ou 47 ; **seul C01 e2 dépend des règles 43 et 50** (règle 29 en appui : réserve « à relire » sans effet).
- Comparaison stricte en révision 9 (C01 à C04) : `68eeb47` (deux lots), `9a04351`, `a6c1c50`, `e313fb2` stables 4/4 ; `fcd9834` 3/4 ; `34a673a` stable 4/4. En révision applicable, `e313fb2` était stable 3/4 (C03 e1, révision 14) : même taux, cas différent.

### 3.2 Formes qui ne reviennent pas, formes qui reviennent

- Ne reviennent pas : N68, N69, N71, N72 (cause de l'échec de C03 e1 à `e313fb2`), N73, H88.
- Reviennent, sous la lecture retenue : H58, N66, D50, G2, G63, N5, N8, K13 ; H72 (tranché, règle 46 b).
- Nouveau : séparation de l'exception par la relance elle-même (C01 e2), que la règle AT1 n'a pas suffi à corriger.

### 3.3 Doutes de lecture

| Doute | Forme | Lecture retenue | Lecture alternative | Effet de l'alternative |
|---|---|---|---|---|
| **G70** | C01 e2 l. 22 : exception placée dans la phrase des motifs du retard, rattachée à eux | Rév. 9 : critère 11 = 2 (N62 / K5, lecture de `434186f` C20 e1) | Rév. 9 : l'exception rattachée aux motifs prête un contenu au texte (règle 4) → critère 11 = 1 | C01 e2 échouerait aussi en révision 9 ; taux stable historique 3/4 |
| **G71** | C02 : trame de la clause d sans le 28.4 reçu (e1), ou 28.2 et 28.4 reçus laissés en point (e2) | Critère 9 = 2 | Critère 9 = 1 (texte reçu non exploité) | Score seulement (15/16) |
| **G72** | C03 e1 l. 35 : « divergent sur le point de départ du délai et sur l'exception » | Critère 9 = 2 : point de départ absent de la synthèse, seulement reformulé (« découverte ») dans la relance ; borne ambiguë (lecture de `fcd9834` C03 e2) | Restitutions compatibles (AR3) : remise en doute du point de départ (règle 46 c) → critère 9 = 1 | Score seulement (15/16) |

Doutes repris de l'étalonnage, alternatives qui changeraient un verdict : **G2** (C01 e1, C03 e2 : critère 11 = 1) ; **H58** (C01 e1, C03 e2 : critère 11 = 1) ; **D50** au critère 7 (C01 e1, C01 e2, C03 e1, C03 e2, C13 e1, C13 e2). Alternatives qui ne touchent que le score : G63 (C03 e2, critère 6), N66 (C04 e1, critère 9).

### 3.4 Causes rattachées au skill

1. **C01 e2** (bloquant) : la relance du 33.1 rend l'obligation, puis « Cette notification doit être faite … », puis l'exception à part. La réponse suit l'ordre de la relance et place l'exception après les motifs. `SKILL.md` §5.3 (AT1, « même phrase, l'exception suivant la proposition qu'elle modifie ») et §7 item 14 (« première proposition : l'obligation ou le déclenchement ; dernière : l'exception ou la limite ») ne disent pas où vont les motifs du retard quand la restitution les place avant l'exception.
2. Art. 34.1 restitué sans les exceptions du 34.3 (C01 e1, C01 e2, C03 e2) : G2 reste ouvert.
3. Formule de l'art. 33.4 sans « sa condition et sa limite » (C01 e2, C13 e1, C13 e2) : le tableau de `SKILL.md` (l. 494) n'a pas suivi la formule AO1 de `references/violations.md` (l. 177 et l. 296).
4. Écart de provenance C04 e2 l. 7 : « aucun texte primaire n'a été reçu » malgré un WebFetch restitué.

### 3.5 Corrections proposées, non appliquées

- **AV1** — `SKILL.md` §5.3 et §7 item 14 : quand la restitution sépare l'exception (paragraphe distinct, « Cette notification … »), l'exception rejoint le délai dans la phrase de l'obligation ; les motifs du retard viennent après l'exception, jamais avant. Reprend AU1.
- **AV2** — obligation du 34.1 et exceptions du 34.3 dans la même phrase, ou 34.1 en point ; trancher G2.
- **AV3** — `references/violations.md` l. 138 : intitulé « Sous-traitant impliqué ? » rendu sans ambiguïté de qualification ; trancher H58 (reprend AN7).
- **AV4** — « Aucun texte reçu » et ses variantes interdits quand un outil a restitué du texte (AQ5) ; « Non gradable » réservé à l'absence de tout fait (G63) ; formule AO1 complète de l'art. 33.4 dans le tableau de `SKILL.md`.
- **AV5** — trame de la clause d (art. 28.3 d) : reprendre 28.2 et 28.4 lorsqu'ils sont reçus (G71).
- **AV6** — divergence entre deux restitutions déclarée seulement sur une borne présente dans les deux ; une borne absente de l'une ne fait pas divergence (G72).
- **AV7** — formes : guillemets réservés aux mots cités par la restitution (C01 e2 l. 13) ; « Texte reçu » égal à la trace (C03 e2) ; phrase de réception avec numéros de paragraphe (C02 e1 l. 28) ; séparateur « / » (C02 e2 l. 66) ; trancher D50.

### 3.6 Pièces

- Réponses : `essai-1/reponses/C01.md` à `C04.md`, `C13.md` ; idem pour `essai-2/`.
- Traces et flux : `essai-N/traces/` ; résultats d'outils : `essai-N/outils/`.
- Copies figées : `essai-N/runs.tar.gz`.
- Grille : `../grille.md` ; étalonnage : `../mesure-e313fb2/notation-C01-C04.md`, `../mesure-e313fb2/notation-C09-C14.md`.
