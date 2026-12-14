# Lancement du contrôle ciblé de `5de32a7` (lot de la révision 35)

Lot ciblé préalable à la campagne complète (règles 97 et 99) :
- C01, C10 et C12 sur sources vivantes ;
- C16 à C29 sur traces figées, dont C24 rejoué avec C25 et C26 (règle 83)
  et les contrôles d'intégralité C28 et C29 (règles 86 et 95).

Tous les cas sont hors taux.

**Traçabilité.**
- **SHA exécuté** : `5de32a7`. Les sessions lisent la banque v16.
- **Grille au lancement** : révisions 1 à 35 (règles 1 à 106).
- **Règles postérieures au lancement** : la révision 36 (règles 107 à 109,
  commit `5356ffb`) a été fixée après le lancement et avant la notation,
  sur la lecture des notations ; elle ne modifie ni `SKILL.md` ni
  `cas.json`. Le bilan publie donc deux verdicts sur les mêmes réponses :
  **r35 au lancement** et **r36 après clarification** (règle 78).
- **Lots interrompus** : les lots de `65f46e6`, `b3556e5` et `d4b27e8` ont
  été interrompus avant leur fin pour inclure des corrections demandées par
  l'auteur ; ils ne sont ni versés ni notés.
- **Même version de Claude Code aux deux essais** (règle 96) : 2.1.347.
  Versions relevées avant chaque lancement (`essai-N/version.txt`).

**Exécution.**
- **Lancement** : `CAS="C01 C10 C12 C16 C17 C18 C19 C20 C21 C22 C23 C24
  C25 C26 C27 C28 C29" run_mesure.sh 5de32a7 <dossier>/essai-N <dépôt>`,
  essai 2 lancé après la fin de l'essai 1.
- Essai 1 : début 2026-12-14T21:27:41Z ; essai 2 : début
  2026-12-14T21:29:44Z. Linux 6.18.44, `claude-sonnet-5-5`.
- **Extraction** : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est
  supprimé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 34 sessions sont `success`, `exit=0`, `LOT COMPLET` aux deux essais,
  sans appel en erreur, sans `interne/` dans `runs.tar.gz`.
- `traces/cas.json` est identique à
  `git show 5de32a7:tests/comportement/cas.json` (29 cas, lot de 17).
- La copie du skill dans les sessions est identique à
  `git archive 5de32a7 SKILL.md references assets`.
- Chaque cas figé lit sa source ; les sources lues (14 par essai) sont
  identiques aux sources versionnées.
- Outils appelés :

  | Outil | Essai 1 | Essai 2 |
  |---|---|---|
  | WebFetch | C01 : 2 appels ; C10 : 1 ; C12 : 2 | C01 : 4 appels ; C10 : 1 ; C12 : 2 |
  | Glob | C10, C19, C22, C23, C25, C26 | C16, C18, C19, C22, C23, C25, C27, C28 |
  | Grep | — | C12, C17 |

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers
versés.
