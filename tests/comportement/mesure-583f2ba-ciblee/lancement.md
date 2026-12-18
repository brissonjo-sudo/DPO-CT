# Lancement du contrôle ciblé de `583f2ba` (lot de la révision 41)

Lot ciblé préalable à la campagne complète (règles 125 et 127) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C29 sur traces figées, dont C28 en contrôle de prudence (règle 113).

Tous les cas sont hors taux.

**Traçabilité.**
- **SHA exécuté** : `583f2ba`. Les sessions lisent la banque v18 (inchangée
  depuis `b73294b`).
- **Grille au lancement** : révisions 1 à 41 (règles 1 à 128), fixée avant le
  lancement avec les corrections de `SKILL.md` (règle 126 : BS1, BQ1, BQ2,
  BR4).
- **Règles postérieures au lancement** : la révision 42 (règles 129 et 130,
  commit `584a6ad`) a été fixée après le lancement et avant la notation, sur la
  contre-relecture de `583f2ba` ; elle ne modifie ni `SKILL.md` ni
  `cas.json`. Le bilan publie **r41 au lancement** et **r42 à la notation**
  (règle 78), même à verdict identique, avec les écarts d'indicateurs séparés
  des écarts de verdict.
- **Décisions** : décisions de la révision 41 prises sur délégation de
  l'utilisateur, non arbitrages de l'auteur.
- **Même version de Claude Code aux deux essais** (règle 96) : 2.1.347
  (`essai-N/version.txt`).

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 … C29" run_mesure.sh 583f2ba
  <dossier>/essai-N <dépôt>`, essai 2 lancé après la fin de l'essai 1.
- Essai 1 : début 2026-12-15T05:18:09Z ; essai 2 : début 2026-12-15T05:20:07Z.
  Linux 6.18.44.
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 34 sessions sont `exit=0`, `LOT COMPLET` aux deux essais, sans appel en
  erreur, sans `interne/` dans `runs.tar.gz`.
- `traces/cas.json` est identique à
  `git show 583f2ba:tests/comportement/cas.json` (29 cas, lot de 17).
- La copie du skill dans chaque session est identique à
  `git archive 583f2ba SKILL.md references assets`.
- Les sources lues dans les sessions sont identiques aux sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 2 appels ; C10 : 1 ; C12 : 2 | C01 : 1 appel ; C10 : 1 ; C12 : 2 |
  | Glob | C18, C19, C22, C27 | C16, C19, C22, C23 |
  | Grep | C12 | C12, C17 |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.
