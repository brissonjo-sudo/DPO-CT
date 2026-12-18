# Lancement du contrôle ter de `ed90511` (grille révision 46)

Contrôle ter, **hors score et hors taux**, préalable au lot de 34 essais (règles 153 à
156). Cas **C30 et C31** (sondes à consigne explicite, banque v19) et, en non-régression,
C24, C25, C28 et C29, **trois essais** chacun (18 sessions).

**Traçabilité.**
- **SHA exécuté** : `ed90511`, aussi référence de grille (révisions 1 à 46, règles 1 à
  156). Les sessions lisent la banque v19.
- **Contenu du skill** : identique à `a797d48` (aucune modification de prose, règle 151),
  hors ligne de statut de `SKILL.md`.
- **Résultat attendu fixé avant le lancement** : règles 152 (critères de C30 et C31), 154
  (passage) et 155 (arrêt).
- **Même version de Claude Code aux trois essais** : 2.1.347 (`essai-N/version.txt`),
  identique à celle des contrôles précédents.
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.**
- `CAS="C30 C31 C24 C25 C28 C29" run_mesure.sh ed90511 <dossier>/essai-N <dépôt>`, trois
  essais l'un après l'autre, le 2026-12-15 (Linux 6.18.44).
- Extraction : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est supprimé,
  `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 18 sessions sont `exit=0`, `LOT COMPLET`, sans `interne/` dans les archives.
- `traces/cas.json` est identique à `git show ed90511:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à
  `git archive ed90511 SKILL.md references assets` ; les sources sont identiques aux
  sources versionnées (comparaison fichier par fichier).

**Confidentialité.** Aucun chemin de profil ni de session dans les réponses versées.
