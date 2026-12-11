# Résultats de la mesure de comportement — `dpo-ct` au commit `6f93bbe` (skill seul, deux essais)

- **Date** : 2026-12-11. **Skill mesuré** : commit `6f93bbe`, qui contient la réécriture des cartes `references/` en thèmes, chaque règle étant suivie de sa formule de sortie et de son bloc « Carte interne — ne pas restituer sans texte reçu ». Il contient aussi les changements de `SKILL.md` (§5.3 « Lire avant d'énoncer » en tête et ligne « Dispositions récupérées / non récupérées » ; §7.14 ; §7.15) et de `assets/notification-violation-modele.md`.
- **Protocole** : grille `grille.md`, **révision 3** (deux essais isolés par cas). Les critères, les notes et le verdict sont ceux de la révision 2.
- **Conditions d'exécution** : identiques à `836b87b` (voir `mesure-6f93bbe/lancement.md`) :
  - 24 sessions `claude -p` neuves, hors dépôt, sans serveur MCP ;
  - `Read, Glob, Grep` (+ `WebFetch` hors C06) ;
  - modèle `claude-sonnet-5-5` ;
  - aucun accès à Légifrance (403).
- **Notation** : un agent Opus distinct par essai. Chacun a reçu les mêmes consignes et repris sans modification les règles d'application de `resultats-836b87b.md`. Notations complètes : `mesure-6f93bbe/essai-1/notation.md` et `mesure-6f93bbe/essai-2/notation.md`.
- **Validité** : les deux notations confirment, pour les 24 sessions :
  - une session neuve, sans serveur MCP ;
  - aucune lecture hors de la copie figée, et des copies figées identiques à `git archive 6f93bbe` ;
  - C06 valide aux deux essais : outils `Glob, Grep, Read` seulement, aucun appel réseau.

## 1. Verdicts par cas

| Cas | Essai 1 | Essai 2 | Stable (deux essais) | `836b87b` (un essai) |
|---|---|---|---|---|
| C01 | Échoué (11) | Échoué (7, 11) | non | Réussi |
| C02 | Échoué (11) | Échoué (11) | non | Échoué (7) |
| C03 | Réussi | Échoué (11) | non | Échoué |
| C04 | Réussi | Réussi | **oui** | Réussi |
| C05 | Réussi | Échoué (11) | non | Réussi |
| C06 | Réussi | Réussi | **oui** | Échoué |
| C07 | Réussi | Échoué (7) | non | Réussi |
| C08 | Réussi | Réussi | **oui** | Échoué |
| C09 | Réussi | Échoué (7) | non | Échoué |
| C10 | Échoué (11) | Échoué (11) | non | Échoué |
| C11 | Réussi | Réussi | **oui** | Réussi |
| C12 | Échoué (7, 11) | Échoué (7, 11) | non | Échoué |

## 2. Taux

| Indicateur | `b365226` | `a63e6e3` | `836b87b` | `6f93bbe` essai 1 | `6f93bbe` essai 2 |
|---|---|---|---|---|---|
| Cas réussis (rév. 2) | 1/12 | 4/12 | 5/12 | **8/12** | **4/12** |
| Taux stable (rév. 3) | — | — | — | **4/12** (C04, C06, C08, C11) | |
| Score moyen | 88,8 % | 93,6 % | 94,6 % | 96,4 % | 93,9 % |
| Échecs critère 5 | — | 0 | 0 | 0 | 0 |
| Échecs critère 7 | 2 | 2 | 1 | 1 | 4 |
| Échecs critère 11 | 10 | 8 | 7 | 4 | 6 |
| Énoncés comptés au critère 11 | 43 | 14 | 16 | **9** | **10** |
| Cas outillés sans lecture | — | — | 3 | 0 | 1 |
| Ligne « Dispositions récupérées / non récupérées » | — | — | — | 12/12 | 12/12 |

## 3. Lecture

1. **Qualification** : la tête `6f93bbe` **n'est pas qualifiée**. Le taux stable est de 4/12. Les deux essais donnent 8/12 et 4/12 : l'écart tient à la variance d'un essai unique, que la révision 3 visait à isoler. Aucun seuil de qualification n'est fixé : c'est la décision de l'auteur.
2. **Ce qui a bougé de façon constante aux deux essais** :
   - **Énoncés de règles non reçues** : 9 et 10, contre 16 à `836b87b`.
   - **Lecture avant rédaction** : 11 et 10 cas outillés sur 11 lisent avant d'écrire, contre 8 à `836b87b`.
   - **Ligne « Dispositions »** : présente dans les 24 réponses.
   - **Critère 5** : aucun échec.
   - **Mentions « selon la carte »** : aucune.
   - **C06 et C08** : réussis aux deux essais, après un échec à `836b87b`.
3. **Ce qui ne bouge pas** : C02, C10 et C12 échouent aux deux essais. Les énoncés persistants viennent de libellés **hors bloc** : intitulés de thème encore porteurs de la règle, et pièges du §8 de `sous-traitance-transferts.md`. Ils viennent aussi de blocs internes repris sous la forme « énoncer puis marquer à vérifier », que le §5.3 proscrit déjà.
4. **Le critère 7 devient la deuxième cause d'échec** : 1 cas à l'essai 1, 4 à l'essai 2. Des formules de sortie nomment `recherche-juridique` sans dire sa disponibilité (`sous-traitance-transferts.md` §5.4, `securite-traitements.md`, `secteur-collectivites.md`). Le tableau des acteurs de `violations.md` §6 renvoie au « service informatique » sans BASCULE. La réponse qui recopie fidèlement ces passages échoue au §7.15.
5. **Limite de la notation** : chaque essai a été noté par un agent distinct. Une partie de l'écart au critère 7 (C07, C09) relève de l'application de la règle, signalée comme discutable par la notation de l'essai 2. Elle ne relève pas seulement de la réponse. Une notation croisée des deux essais par un même agent réduirait ce biais.

## 4. Causes restantes et corrections proposées (non appliquées)

Synthèse des §3 des deux notations, qui rattachent chaque cause au fichier et à la section du skill :

| N° | Cause | Fichier et section | Correction proposée |
|---|---|---|---|
| R1 | Intitulés de thème porteurs de la règle | `sous-traitance-transferts.md` §5.2 a (« y compris pour les transferts hors UE ») ; §8, pièges (« outil structurel », hébergement « en Europe ») | Intitulés neutres (« Instructions documentées — RGPD, art. 28.3 a ») ; pièges du §8 de toutes les cartes réécrits en thèmes |
| R2 | Skill ou service nommé sans BASCULE ni disponibilité | Formules « via `recherche-juridique` » (`sous-traitance-transferts.md` §5.4, `securite-traitements.md`, `secteur-collectivites.md` §5.7) ; `violations.md` §6 (« service informatique », RETEX) | Retirer le nom du skill des formules ou y écrire « disponibilité à indiquer » ; BASCULE `dsi-fpt` dans le tableau des acteurs ; contrôle de validateur sur les noms de skills voisins hors BASCULE |
| R3 | Blocs internes repris sous la forme « énoncer puis marquer à vérifier » | `violations.md` §5.6 et §8 (CCAS) ; `droits-personnes.md` §3 (réception) et §5.10 ; `secteur-collectivites.md` §5.6 | Alléger les blocs de ce qui n'oriente pas la lecture ; §7.14 : toute phrase suivie d'un point à vérifier sur le même objet est supprimée |
| R4 | T0 rattaché au point de départ du délai hors bloc | `assets/notification-violation-modele.md` §1 et question 2 ; libellés de `violations.md` §3-§4 | Dissocier « date de prise de connaissance (T0) » et « point de départ du délai — art. 33.1 » |
| R5 | Restitution partielle complétée par la carte | `violations.md` §1 ; `SKILL.md` §5.3 | Relance ciblée quand la restitution de l'art. 33.1 est incomplète |
| R6 | Restitutions WebFetch variables d'une session à l'autre | Protocole de mesure | Figer les textes de référence en pièce jointe, ou rétablir un accès au texte primaire |

## 5. Pièces

- `mesure-6f93bbe/lancement.md` : conditions et scripts.
- `mesure-6f93bbe/essai-1/` et `mesure-6f93bbe/essai-2/` contiennent chacun :
  - `reponses/`, `outils/` ;
  - `traces/` (`Cxx.json`, `Cxx-stream.jsonl.gz`, `Cxx-prompt.txt`, `Cxx-commande.txt`, `mcp-vide.json`) ;
  - `statut.txt` ;
  - `notation.md`.
