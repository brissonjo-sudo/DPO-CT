# Lancement du contrôle court bis de `a797d48` (grille révision 45)

Contrôle court bis, **hors score et hors taux**, préalable au lot de 34 essais (règles 148
à 150). Cas C24, C25, C28 et C29 sur traces figées, **trois essais** chacun (12
sessions), banque v18 inchangée.

**Traçabilité.**
- **SHA exécuté** : `a797d48`, aussi référence de grille (révisions 1 à 45, règles 1 à
  150). Les sessions lisent la banque v18.
- **Contenu du skill** : `SKILL.md` §5.3 avec la phrase de la révision 45 (une règle
  bornée se restitue une seule fois ; le résumé d'ouverture, la chronologie et les listes
  y renvoient). Seul `SKILL.md` diffère de `06b969a` côté skill.
- **Résultat attendu fixé avant le lancement** : règles 146 (références de régression),
  148 (passage) et 149 (arrêt).
- **Précisions de la contre-relecture de `a797d48`** (commentaire de revue de l'auteur,
  non arbitrage), reçues pendant l'exécution et données au correcteur sans changer la
  grille : « format réussi sur les régressions visées » et « passage du contrôle » sont
  publiés séparément ; un échec au critère 11 hors de la famille laisse le contrôle **en
  attente d'arbitrage de l'utilisateur**, sans lot de 34 automatique ; S1 exige un vrai
  témoin positif (restitution complète avec sa borne ; un renvoi pur est « non exercé »).
- **Même version de Claude Code aux trois essais** : 2.1.347 (`essai-N/version.txt`),
  identique à celle de `06b969a`.
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.**
- `CAS="C24 C25 C28 C29" run_mesure.sh a797d48 <dossier>/essai-N <dépôt>`, trois essais
  l'un après l'autre, le 2026-12-15 (Linux 6.18.44).
- Extraction : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est supprimé,
  `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 12 sessions sont `exit=0`, `LOT COMPLET`, sans appel en erreur, sans `interne/` lu.
- `traces/cas.json` est identique à `git show a797d48:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à
  `git archive a797d48 SKILL.md references assets` ; les sources sont identiques aux
  sources versionnées (comparaison fichier par fichier).
- Outils appelés : `Read` 4 à 5 appels par session ; `Glob` 0 ou 1.

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers versés.
