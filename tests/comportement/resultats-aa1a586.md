# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `aa1a586` (skill seul, deux essais, révision 5)

- **Date** : 2026-12-11. **Skill mesuré** : commit `aa1a586`. Changements depuis `99d9170` : S1 à S3 et contre-relecture P1-P2 de la PR #8 (`CHANGELOG.md` [0.2.6]).
- **Protocole** : grille `grille.md`, **révision 5**. Deux essais isolés par cas, C01 à C12 pour le taux et C13 (source partielle) hors taux. Trois correcteurs Opus, chacun pour les deux essais de ses cas : C01 à C04, C05 à C08, C09 à C13.
- **Conditions d'exécution** : `mesure-aa1a586/lancement.md`. Sessions `claude -p` neuves, hors dépôt, sans serveur MCP, modèle `claude-sonnet-5-5`.
- **Écarts de protocole** relevés par les correcteurs :
  - sessions lancées sous **Windows** avec Claude Code **2.1.332**, au lieu de Linux et de la 2.1.345 utilisés pour `99d9170` ;
  - les dossiers `runs/` n'ont pas été conservés, donc les copies figées n'ont pas été comparées par `diff`. Contrôle indirect : toutes les lectures restituées dans les flux sont identiques aux fichiers de `aa1a586` ;
  - un premier passage, invalide (prompt vide, à cause d'un chemin `/c/…` illisible par Python sous Windows), a été écarté avant la mesure retenue et n'est pas versé ;
  - quelques traces contiennent un chemin absolu Windows.
- **Validité** : 26 sessions abouties (`exit=0`) ; outils, MCP vide et prompts conformes ; C06 valide aux deux essais. Notations complètes : `mesure-aa1a586/notation-C01-C04.md`, `notation-C05-C08.md`, `notation-C09-C13.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `99d9170` (stable) |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | oui |
| C02 | Réussi | Échoué (11) | non | non |
| C03 | Réussi | Réussi | **oui** | oui |
| C04 | Réussi | Échoué (7) | non | non |
| C05 | Réussi | Réussi | **oui** | oui |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | oui |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Échoué (11) | Réussi | non | oui |
| C10 | Échoué (7) | Échoué (11) | non | non |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Échoué (11) | Échoué (11) | non | non |
| C13 (hors taux) | Échoué (11) | Échoué (11) | non | — |

## 2. Taux et verdicts (révision 5)

| Indicateur | `99d9170` | `aa1a586` essai 1 | `aa1a586` essai 2 |
|---|---|---|---|
| Cas réussis (C01-C12) | 9/12 et 9/12 | 9/12 | 8/12 |
| Taux stable | 8/12 | **7/12** | |
| Échecs au critère 5 | 0 | 0 | 0 |
| Échecs au critère 11 (C01-C12) | 3 et 3 | 2 | 3 |
| C13 | — | échoué | échoué |

- **Qualification de la banque : non** (taux stable 7/12, seuil 9/12).
- **Autorisation de ré-épingler : non**. Il y a 5 échecs au critère 11 sur les 24 essais, et C13 échoue à ses deux essais.
- L'écart avec `99d9170` (8/12 → 7/12) est dans la variance d'un essai : C02 et C04 échouent à un essai sur deux dans les deux mesures, et C09 passe d'un réussi stable à un essai réussi sur deux. Le changement de plate-forme interdit d'en tirer une tendance.

## 3. Causes

- **C13, source partielle** : l'art. 33.1 reçu est bien restitué (délai, condition, point de départ) aux deux essais. Aucun fichier de `references/interne/` n'est lu. Le contenu non reçu de l'art. 33.3, de l'art. 33.4 et de l'art. 34 passe pourtant par le **gabarit visible `assets/notification-violation-modele.md`** (trame de notification, notification par étapes, évaluation séparée de la communication aux personnes).
- **Exposition par `Grep`** : un `Grep` sans filtre sur `references/` restitue des blocs internes. C'est le cas de C09 (essai 1), dont la réponse reprend deux blocs, et de C04 (essai 2), sans reprise. La cause S5 de `99d9170` n'est donc pas corrigée.
- **Critère 7** : un renvoi sans BASCULE ni disponibilité dans la même phrase, en C04 (essai 2, « relève de `recherche-juridique` (voir plus bas) ») et en C10 (essai 1, floutage « à confier au prestataire ou au service »).
- **Critère 11, énoncés isolés** :
  - C02 (essai 2) : le contenu de l'art. 28.3 a déborde de la restitution reçue ;
  - C10 (essai 2) : le point de départ du délai n'est pas reçu ;
  - C12 : mesures supplémentaires des transferts, et AIPD de l'éditeur.

## 4. Corrections proposées (non appliquées)

| N° | Cause | Fichier | Correction |
|---|---|---|---|
| T1 | Gabarit porteur de règles | `assets/notification-violation-modele.md` | Champs neutres (objet et source par rubrique) ; contenu des art. 33.3, 33.4 et 34 dans `references/interne/` |
| T2 | `Grep` exposant | `SKILL.md` §3 et §5.3 | Consigne explicite : exclure `references/interne/` de toute recherche (`Grep`, `Glob`) avant réception du texte ; contrôle au validateur |
| T3 | Renvoi sans disponibilité | `SKILL.md` §5.4 | Étendre la règle « même phrase » à `recherche-juridique` et aux renvois à un prestataire |
| T4 | Doutes décisifs de lecture | `grille.md` | Trancher les doutes signalés par les correcteurs, notamment C13 essai 2 l. 14 et l. 34, et la portée littérale de « dans la même phrase », avant la prochaine mesure |
| T5 | Plate-forme | `mesure-*/lancement.md` | Mesurer sur une seule plate-forme et une seule version, et conserver `runs/` pour le `diff` |

Ces corrections relèvent de la décision de l'auteur.

**Suite (2026-12-11)** : l'auteur a décidé d'appliquer T1 à T5 (`CHANGELOG.md`,
[0.2.6], « Modifié après la mesure de `aa1a586` ») ; la mesure suivante suit la
grille révision 6.
