# Lancement du contrôle quater de `3de4388` (grille révision 54)

Contrôle quater, **hors score et hors taux**, préalable au lot de 34 essais (règles 173 à
184). Cas **C22, C28, C25 et C16**, avec **C18 et C27** comme témoins, banque v19 inchangée,
**trois essais** chacun (18 sessions).

**Traçabilité.**
- **SHA exécuté** : `3de4388`. **Grille annoncée au lancement** : révision 54 (règles 1 à 184).
  Les sessions lisent la banque v19.
- **Contenu du skill** : identique à celui de `c43ea49` (gabarit de `SKILL.md` §5.3, révision 53) ;
  `3de4388` ne change que la grille.
- **Résultat attendu fixé avant le lancement** : règles 173 à 184 (un témoin par forme visée,
  « non exercé » ne vaut jamais passage, réserve justifiée distinguée de l'abstention, preuve
  par essai, étape de décision isolée sans relecture = critère 11).
- **Même version de Claude Code aux trois essais** : 2.1.347 (`essai-N/version.txt`).
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.**
- `CAS="C22 C28 C25 C16 C18 C27" run_mesure.sh 3de4388 <dossier>/essai-N <dépôt>`, trois essais
  l'un après l'autre, le 2026-12-15 (Linux 6.18.44).
- Extraction : `traces_stream.py`, puis `gzip -n` des flux. `runs/` est supprimé,
  `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 18 sessions sont `exit=0`, `LOT COMPLET`, sans `interne/` dans les archives.
- `traces/cas.json` est identique à `git show 3de4388:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à `git archive 3de4388 SKILL.md references
  assets` ; les sources sont identiques aux sources versionnées (fichier par fichier).
- Aucun `is_error`, stderr vide, aucun chemin de profil ni de session dans les réponses.

**Précision de l'auteur (contre-relecture de `3de4388`).** Le « non exercé » de l'étape de
décision isolée (règle 184) est une limite de couverture, non un cinquième témoin obligatoire ;
un échec bloquant si le défaut apparaît.
