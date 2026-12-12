# Lancement du lot restreint C15 sur `fbaf48c` (grille révision 10, règle 21)

- Cas : **C15** seul (`CAS="C15"`), deux essais isolés ; demande de C11 ;
  source figée `sources/C15-rgpd-art35-sans-6.txt` (RGPD, art. 35,
  paragraphes 1 à 5 et 7 à 11), sans outil de recherche (outils `Read`,
  `Glob`, `Grep`).
- Commit : `fbaf48c`, dont la copie déployée (`SKILL.md`, `references/`,
  `assets/`) est identique à celle de `9a04351` (`git diff 9a04351 fbaf48c
  -- SKILL.md references assets` vide) ; seule la banque change (ajout de
  C15).
- Lancement : `CAS="C15" run_mesure.sh fbaf48c <dossier>/essai-N <dépôt>`,
  essai 1 puis essai 2, dossiers vides, sorties copiées ici ; extraction
  `traces_stream.py`, `gzip -n` des flux, `runs/` supprimé.
- Plate-forme : Linux, Claude Code 2.1.346, `claude-sonnet-5-5`
  (`essai-N/plateforme.txt`), plate-forme de référence.
- Statut : 1 session sur 1 par essai, `exit=0`, `LOT COMPLET` aux deux
  essais. Lot restreint : aucun taux sur 12 (règle 17) ; hors taux, non
  bloquant (règle 21).
