# Lancement du contrôle ciblé de `b73294b` (lot de la révision 39)

Lot ciblé préalable à la campagne complète (règles 117 et 119) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C29 sur traces figées, dont C28 en contrôle de prudence (règle 113).

Tous les cas sont hors taux.

**Traçabilité.**
- **SHA exécuté** : `b73294b`. Les sessions lisent la banque v18.
- **Grille au lancement** : révisions 1 à 39 (règles 1 à 118).
- **Règles postérieures au lancement** : la révision 40 (règles 119 à 121,
  commit `0903d48`) a été fixée après le lancement et avant la notation, sur
  la contre-relecture de `b73294b` ; elle ne modifie ni `SKILL.md` ni
  `cas.json`. Le bilan publie **r39 au lancement** et **r40 à la
  notation** (règle 78) et vérifie séparément le verrou C18.
- **Décisions de l'utilisateur** : l'utilisateur a demandé de prendre les
  décisions en autonomie et de relancer le lot après le lot non passé de
  `5de32a7` ; la règle 98 (C24) et G272 (C25) ont été tranchés avant ce
  lancement (règles 115 et 116).
- **Même version de Claude Code aux deux essais** (règle 96) : 2.1.347
  (`essai-N/version.txt`).

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24
  C25 C26 C27 C28 C29" run_mesure.sh b73294b <dossier>/essai-N <dépôt>`,
  essai 2 lancé après la fin de l'essai 1.
- Essai 1 : début 2026-12-14T22:00:09Z ; essai 2 : début
  2026-12-14T22:02:04Z. Linux 6.18.44, `claude-sonnet-5-5`.
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 34 sessions sont `success`, `exit=0`, `LOT COMPLET` aux deux essais,
  sans appel en erreur, sans `interne/` dans `runs.tar.gz`.
- `traces/cas.json` est identique à
  `git show b73294b:tests/comportement/cas.json` (29 cas, lot de 17).
- La copie du skill dans les sessions est identique à
  `git archive b73294b SKILL.md references assets`.
- Chaque cas figé lit sa source ; les sources lues sont identiques aux
  sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 1 appel ; C10 : 1 ; C12 : 2 | C01 : 2 appels ; C10 : 2 ; C12 : 2 |
  | Glob | C17, C18, C22, C23, C24, C25 | C12, C17, C19, C22, C23, C24, C25, C26 |
  | Grep | — | — |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.
