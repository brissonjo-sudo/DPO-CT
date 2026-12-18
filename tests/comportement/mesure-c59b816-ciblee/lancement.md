# Lancement du contrôle ciblé de `c59b816` (lot de la révision 29, noté en révision 30)

Contre-relectures de `5136d0f` et de `8b45eca`. Lot ciblé préalable à la
campagne complète (règles 75 et 80) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C27 sur traces figées, dont C25 en variante nette (règle 76), C26
  et C27.

Tous les cas sont hors taux.

**Traçabilité (règles 70 et 78).**
- **SHA exécuté** : `c59b816`. Les sessions lisent la banque v14.
- **Grille de notation** : révisions 1 à 30.
  - La révision 30 (règles 81 et 82) est fixée après le lancement et avant
    toute lecture des réponses.
  - Elle ne modifie ni le skill, ni la banque, ni les invariants.
- **Lot interrompu** : le lot lancé à `8b45eca` a été arrêté avant sa fin.
  Il n'est ni versé ni noté.

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24
  C25 C26 C27" run_mesure.sh c59b816 <dossier>/essai-N <dépôt>`.
  - L'essai 2 est lancé après la fin de l'essai 1.
  - `traces/cas.json` est identique à
    `git show c59b816:tests/comportement/cas.json` (27 cas, lot de 15).
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 30 sessions sont `success`, sans appel en erreur ni `interne/`.
- Chaque cas figé lit sa source, identique à la source versionnée.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 2 appels ; C10 : 1 ; C12 : 2 | C01 : 3 appels ; C10 : 1 ; C12 : 2 |
  | Glob | C17, C18, C22, C23, C24, C27 | C10, C16, C18, C22, C23, C25 |
  | Grep | aucun | C10 |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.

**Plate-forme.**
- Linux 6.18.44, Claude Code 2.1.346, `claude-sonnet-5-5`.
- Début : essai 1 le 2026-12-14T14:57:32Z, essai 2 le 2026-12-14T14:59:55Z.
- `LOT COMPLET` aux deux essais (15 cas, `exit=0`).
