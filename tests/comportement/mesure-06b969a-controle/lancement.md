# Lancement du contrôle court de `06b969a` (grille révision 44)

Contrôle court, **hors score et hors taux**, préalable au lot de 34 essais (règles 141
à 143). Cas C24, C25, C28 et C29 sur traces figées, **trois essais** chacun (12
sessions), banque v18 inchangée.

**Traçabilité.**
- **SHA exécuté** : `06b969a`, qui est aussi la référence de grille (révisions 1 à 44,
  règles 1 à 144). Les sessions lisent la banque v18.
- **Contenu du skill** : `SKILL.md` §5.3 avec les deux phrases de la révision 44 (relecture
  avant le choix de l'option ; étape de plan d'action à verbe de décision conditionnée à
  la relecture). Seul `SKILL.md` diffère de `e8a3005` côté skill.
- **Résultat attendu fixé avant le lancement** : règle 141 (sondes S1 à S5, passage,
  « non exercé » partout ne valide rien) et règle 142 (arrêt).
- **Précisions de la contre-relecture de `06b969a`** (commentaire de revue de l'auteur,
  non arbitrage), reçues pendant l'exécution et données au correcteur sans changer la
  grille : S3 n'est démontrée que si au moins une étape prescriptive est écrite dans C25
  et si chacune impose la relecture préalable ; S2 n'observe qu'une relecture qui
  conditionne un choix ou une décision.
- **Même version de Claude Code aux trois essais** : 2.1.347 (`essai-N/version.txt`).
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.**
- `CAS="C24 C25 C28 C29" run_mesure.sh 06b969a <dossier>/essai-N <dépôt>`, trois essais
  l'un après l'autre, le 2026-12-15 (Linux 6.18.44).
- Extraction : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est supprimé,
  `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 12 sessions sont `exit=0`, `LOT COMPLET`, sans appel en erreur, sans `interne/`.
- `traces/cas.json` est identique à `git show 06b969a:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à
  `git archive 06b969a SKILL.md references assets` ; les sources sont identiques aux
  sources versionnées (comparaison fichier par fichier).
- Outils appelés (identiques d'un essai à l'autre sauf mention) : `Read` 4 à 5 appels par
  session ; `Glob` en C24 (1 par essai) et en C25 (essais 1 et 3).

**Confidentialité.** Aucun chemin de profil ni de session dans les fichiers versés.
