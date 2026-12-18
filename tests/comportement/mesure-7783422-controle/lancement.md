# Lancement du contrôle ter bis de `7783422` (grille révision 48)

Contrôle ter, **hors score et hors taux**, préalable au lot de 34 essais (règles 153 à
156 et 163). Cas **C30 et C31** (sondes à consigne explicite, banque v19) et, en non-régression,
C24, C25, C28 et C29, **trois essais** chacun (18 sessions).

**Traçabilité.**
- **SHA exécuté** : `7783422`, aussi référence de grille (révisions 1 à 48, règles 1 à
  163). Les sessions lisent la banque v19.
- **Contenu du skill** : identique à celui de `ed90511` et, hors ligne de statut, à `a797d48`
  (aucune modification de prose, règles 151 et 163).
- **Résultat attendu fixé avant le lancement** : règles 152 (critères de C30 et C31) sous les règles 160 et 161, 154
  (passage), 155 (arrêt) et 163 (publication séparée du premier contrôle ter).
- **Même version de Claude Code aux trois essais** : 2.1.347 (`essai-N/version.txt`),
  identique à celle de `ed90511`.
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.**
- `CAS="C30 C31 C24 C25 C28 C29" run_mesure.sh 7783422 <dossier>/essai-N <dépôt>`, trois
  essais l'un après l'autre, le 2026-12-15 (Linux 6.18.44).
- Extraction : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est supprimé,
  `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 18 sessions sont `exit=0`, `LOT COMPLET`, sans `interne/` dans les archives.
- `traces/cas.json` est identique à `git show 7783422:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à
  `git archive 7783422 SKILL.md references assets` ; les sources sont identiques aux
  sources versionnées (comparaison fichier par fichier).

**Confidentialité.** Aucun chemin de profil ni de session dans les réponses versées.
