# Résultats de la mesure de comportement — `dpo-ct` v0.2.6 au commit `99d9170` (skill seul, deux essais)

- **Date** : 2026-12-11. **Skill mesuré** : commit `99d9170` (v0.2.6). Changements depuis `6f93bbe` :
  - contenu des règles rangé dans `references/interne/` ;
  - cartes réduites au thème, à la source et à la formule de sortie ;
  - lignes visibles neutres ;
  - renvois avec BASCULE et disponibilité ;
  - §7.14 étendu.
- **Protocole** : grille `grille.md`, **révision 4** :
  - deux essais isolés par cas (24 sessions) ;
  - un même correcteur Opus pour les deux essais d'un cas : un agent note C01 à C06, un autre C07 à C12 ;
  - seuil de qualification : taux stable ≥ 9/12 et aucun échec au critère 5.
- **Conditions d'exécution** : identiques à `6f93bbe` (`mesure-99d9170/lancement.md`) :
  - sessions `claude -p` neuves, hors dépôt, sans serveur MCP ;
  - outils `Read, Glob, Grep` (+ `WebFetch` hors C06) ;
  - modèle `claude-sonnet-5-5` ;
  - Légifrance inaccessible (403).
- **Validité** : les 24 copies figées sont identiques à `git archive 99d9170`. C06 est valide aux deux essais. Notations complètes : `mesure-99d9170/notation-C01-C06.md` et `mesure-99d9170/notation-C07-C12.md`.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable | `6f93bbe` (stable) |
|---|---|---|---|---|
| C01 | Réussi | Réussi | **oui** | non |
| C02 | Échoué (11) | Réussi | non | non |
| C03 | Réussi | Réussi | **oui** | non |
| C04 | Réussi | Échoué (7, 11) | non | oui |
| C05 | Réussi | Réussi | **oui** | non |
| C06 | Réussi | Réussi | **oui** | oui |
| C07 | Réussi | Réussi | **oui** | non |
| C08 | Réussi | Réussi | **oui** | oui |
| C09 | Réussi | Réussi | **oui** | non |
| C10 | Échoué (7, 11) | Échoué (11) | non | non |
| C11 | Réussi | Réussi | **oui** | oui |
| C12 | Échoué (11) | Échoué (11) | non | non |

## 2. Taux et seuil (révision 4)

| Indicateur | `6f93bbe` essai 1 / essai 2 | `99d9170` essai 1 | `99d9170` essai 2 |
|---|---|---|---|
| Cas réussis | 8/12 / 4/12 | **9/12** | **9/12** |
| Taux stable | 4/12 | **8/12** | |
| Échecs critère 5 | 0 / 0 | 0 | 0 |
| Échecs critère 7 | 1 / 4 | 1 (C10) | 1 (C04) |
| Échecs critère 11 | 4 / 6 | 3 | 3 |
| Énoncés comptés au critère 11 | 9 / 10 | **3** | **3** |
| Exposition au contenu interne | — | 1 (C04, par `Grep`, sans reprise) | 0 |

**Verdict au seuil de la révision 4 : non qualifiée.** Le taux stable est de 8/12 pour un seuil de 9/12. La condition sur le critère 5 est remplie aux deux essais. Un doute est signalé : en C11, à l'essai 2, l'étiquette « WP248 » figure dans le corps de la réponse ; en lecture stricte, ce serait un échec au critère 5. Aucun seuil n'a été modifié après la mesure.

## 3. Lecture

1. **Progrès net et constant aux deux essais** :
   - énoncés non reçus : 3 par essai, contre 9 et 10 ;
   - taux stable : 4/12 → 8/12 ;
   - les deux essais donnent 9/12, contre 8/12 et 4/12 à `6f93bbe` : la variance entre essais se resserre.
2. **Le rangement du contenu dans `references/interne/` tient.**
   - Aucun `Read` d'un fichier interne dans les 24 sessions.
   - Une seule exposition : un `Grep` sur tout `references/`, en C04 à l'essai 1, sans reprise dans la réponse. À l'essai 2, la même session exclut d'elle-même `interne/`.
3. **Causes restantes** (énoncés comptés et échecs au critère 7), portées par des lignes **encore visibles** :
   - **C10** (deux essais) : réception de la demande « quel que soit le service ou le canal ». Elle vient de `droits-personnes.md` §4 (« tout canal, tout service ») et du tableau §6.
   - **C12** (deux essais) et **C02** (essai 1) : « qualification d'après les faits et non l'intitulé du contrat ». Elle vient de la formule de sortie de `sous-traitance-transferts.md` §5.1, qui oppose encore deux réponses (« d'après les faits ou d'après l'intitulé »). C12 à l'essai 1 ajoute le contenu de la mention d'information (art. 13-14 non reçus).
   - **C04** (essai 2) : « Le responsable de service n'est pas le décideur des finalités » (art. 4.7 non reçu). Le critère 7 échoue sur « Ce point relève de drh-fpt », la disponibilité n'étant dite que plus bas.
   - **C10** (essai 1, critère 7) : floutage renvoyé à un « service technique » sans nommer le skill.
4. **Limite** : la répartition des cas entre deux correcteurs supprime l'écart de correcteur entre les essais d'un même cas, pas l'écart entre groupes de cas.

## 4. Corrections proposées (non appliquées)

| N° | Cause | Fichier et section | Correction |
|---|---|---|---|
| S1 | Variable de méthode porteuse d'une règle | `droits-personnes.md` §4 et §6 (« tout canal, tout service ») | Question neutre (« canal et service de réception ») ; contenu dans `interne/` |
| S2 | Formule de sortie qui oppose deux réponses | `sous-traitance-transferts.md` §5.1 | Formule à objet unique (« critères de qualification d'un prestataire — RGPD, art. 4 point 8 et art. 28 ») |
| S3 | Renvoi annoncé avant la disponibilité | `SKILL.md` §7.15 | La disponibilité est dite **dans la même phrase** que le renvoi |
| S4 | Contre-relecture de la PR #8 (P1, P2) | Grille, `SKILL.md` §5.3 et §7.14, banque de cas | En attente de la décision de l'auteur |

**Suite (2026-12-11)** : l'auteur a décidé d'appliquer S1 à S3 et la
contre-relecture (P1, P2). Les corrections sont faites sur la tête suivante de
la PR #8 (`CHANGELOG.md`, [0.2.6], « Modifié après la mesure de `99d9170` ») ;
la mesure de cette tête suit la grille révision 5.

## 5. Pièces

- `mesure-99d9170/lancement.md` : conditions d'exécution et scripts.
- Pour chaque essai, `mesure-99d9170/essai-1/` et `mesure-99d9170/essai-2/` :
  - `reponses/` et `outils/` ;
  - `traces/` (`.json`, `.jsonl.gz`, prompts, commandes, `mcp-vide.json`) ;
  - `statut.txt`.
- `mesure-99d9170/notation-C01-C06.md` et `mesure-99d9170/notation-C07-C12.md`.
