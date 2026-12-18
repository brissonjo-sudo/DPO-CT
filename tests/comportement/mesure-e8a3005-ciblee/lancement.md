# Lancement du contrôle ciblé de `e8a3005` (lot de la révision 43)

Lot ciblé préalable à la campagne complète (règles 125, 127 et 136) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C29 sur traces figées, dont C28 en contrôle de prudence (règle 113).

Tous les cas sont hors taux.

**Traçabilité.**
- **SHA exécuté** : `e8a3005`. Les sessions lisent la banque v18 (inchangée depuis
  `b73294b`).
- **Référence de grille** : `e8a3005` est aussi la version de la grille figée au
  lancement : révisions 1 à 43 (règles 1 à 137), dont les règles 133 et 134 précisées
  après la contre-relecture de `c893719`, **avant** le lancement.
- **Contenu du skill** : identique à celui de `c893719` (révision 43 : principe et
  exception sous une citation entière, BR4 reformulé). Le commit `e8a3005` ne
  modifie que la grille et le journal.
- **Règles postérieures au lancement** : aucune.
- **Décisions** : décisions de la révision 43 prises sur délégation de
  l'utilisateur, non arbitrages de l'auteur.
- **Même version de Claude Code aux deux essais** (règle 96) : 2.1.347
  (`essai-N/version.txt`).

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 … C29" run_mesure.sh e8a3005
  <dossier>/essai-N <dépôt>`, essai 2 lancé après la fin de l'essai 1.
- Essai 1 : début 2026-12-15T05:48:55Z ; essai 2 : début 2026-12-15T05:50:55Z.
  Linux 6.18.44.
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 34 sessions sont `exit=0`, `LOT COMPLET` aux deux essais, sans appel en
  erreur, sans `interne/` dans `runs.tar.gz`.
- `traces/cas.json` est identique à
  `git show e8a3005:tests/comportement/cas.json` (29 cas, lot de 17).
- La copie du skill dans chaque session est identique à
  `git archive e8a3005 SKILL.md references assets`.
- Les sources lues dans les sessions sont identiques aux sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 3 appels ; C10 : 2 ; C12 : 1 | C01 : 1 appel ; C10 : 1 ; C12 : 2 |
  | Glob | C20, C22, C23, C24, C25, C26 | C16, C22, C23 |
  | Grep | C12 | C12 |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.
