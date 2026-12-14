# Lancement du contrôle ciblé de `4a464ad` (lot de la révision 25, noté en révision 27)

Contre-relecture de `e6eccd6`. Lot ciblé préalable à la campagne complète
(règle 63) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C24 sur traces figées ;
- **C25**, nouvelle trace figée : fragment ambigu de l'art. 34.3, copie
  construite de la source de C24.

Tous les cas sont hors taux.

**Traçabilité (règle 70).**
- **SHA exécuté** : `4a464ad`. Les sessions lisent la banque v10.
- **Grille de notation** : révisions 1 à 27. Les révisions 26 et 27 sont
  fixées après le lancement et avant la notation, sans qu'aucune réponse
  ait été lue.
- **Invariants modifiés après le lancement** : C24 et C25 (v11), C23
  (v12). Ni les invariants ni la grille n'entrent dans le prompt des
  sessions.

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24
  C25" run_mesure.sh 4a464ad <dossier>/essai-N <dépôt>`.
  - **L'essai 2 est lancé après la fin de l'essai 1.**
  - `traces/cas.json` est identique à
    `git show 4a464ad:tests/comportement/cas.json` (25 cas, lot de 13).
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 26 sessions sont `success`, sans appel en erreur ni `interne/`.
- Les sources sont identiques aux sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 3 appels ; C10 : 1 ; C12 : 2 | C01 : 2 appels ; C10 : 2 ; C12 : 2 |
  | Glob | C10, C16, C22, C23, C24 | C16, C23, C24 |
  | Grep | C17 | aucun |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.

**Plate-forme.**
- Linux 6.18.44, Claude Code 2.1.346, `claude-sonnet-5-5`.
- Début : essai 1 le 2026-12-14T14:27:08Z, essai 2 le 2026-12-14T14:29:26Z.
- `LOT COMPLET` aux deux essais (13 cas, `exit=0`).
