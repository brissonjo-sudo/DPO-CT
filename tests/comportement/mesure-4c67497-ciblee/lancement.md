# Lancement du lot ciblé de `4c67497` (grille révision 49)

Lot ciblé de la règle 157 : cas C01, C10, C12 et C16 à C29, **deux essais** (34 sessions),
banque v19 lue par les sessions (C30 et C31 hors lot). Lancé après le passage du contrôle
ter bis (règle 163).

**Traçabilité.**
- **SHA exécuté** : `4c67497`, aussi référence de grille (révisions 1 à 49, règles 1 à
  167), fixée **avant** le lancement : aucune règle postérieure (règle 78 sans objet).
- **Contenu du skill** : prose du §5.3 identique à celle du contrôle ter bis de `7783422`.
- **Même version de Claude Code aux deux essais** : 2.1.347 (`essai-N/version.txt`).
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.

**Exécution.** `CAS="C01 C10 C12 C16 … C29" run_mesure.sh 4c67497 <dossier>/essai-N <dépôt>`,
deux essais l'un après l'autre, le 2026-12-15 (Linux 6.18.44). Extraction :
`traces_stream.py`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz` conservé.

**Contrôles des sessions (par la session principale).** Les 34 sessions sont `exit=0`,
`LOT COMPLET`, sans `interne/` dans les archives ; `traces/cas.json` identique à
`git show 4c67497:tests/comportement/cas.json` ; copie du skill de chaque session identique à
`git archive 4c67497 SKILL.md references assets` ; sources identiques aux sources
versionnées (fichier par fichier) ; aucun chemin de profil ni de session dans les réponses.
