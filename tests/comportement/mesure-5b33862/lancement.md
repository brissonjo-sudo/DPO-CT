# Lancement de la mesure de référence de la 0.2.3 (`5b33862`, grille révision 67)

C01 à C13, C34 et C35, banque v23, **trois essais** chacun : 45 sessions (règle 237).

**Traçabilité.**
- **Skill** : commit `5b33862` (v0.2.3), dont les cartes et les gabarits sont identiques à ceux du plugin
  installé ; son `SKILL.md` diffère par la surcharge du plugin (`description` et métadonnées), non mesurée.
- **Banque, sources et lanceur** : commit `413a023`, poussé avant le lancement. **Grille annoncée** : révision 67
  (règles 1 à 238). Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351, modèle `claude-sonnet-5-5` pour les 45 sessions,
  comme la campagne de `3cfe4ca`.
- **Décision de lancer** : utilisateur, le 2026-12-23.

**Exécution.** `SKILL_SHA=5b33862 CAS="…" run_mesure.sh 413a023 <dossier>/tranche-X/essai-N <dépôt>`, deux
tranches successives par essai (a : C01 à C12 ; b : C13, C34 et C35), essais 1, 2 puis 3, dossiers hors du dépôt
et du profil utilisateur, mise à jour automatique désactivée. Extraction : `traces_stream.py`, `gzip -n` des flux,
`runs.tar.gz` conservé.

**Contrôles des sessions.** 45 sessions `success`, six tranches `LOT COMPLET`, aucune relance ; banque et sources
identiques à `413a023`, skill identique à `5b33862` ; sources lues dans la trace ; aucun serveur MCP ; aucun outil
de recherche en C06 ; stderr vide ; aucune erreur d'outil.

**Notation à l'aveugle.** Les correcteurs reçoivent une copie des réponses et de la grille sans les règles 237 et
238, sans la version mesurée ni l'objet de la comparaison.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute notation, flux
non compressés. Fins de ligne Windows normalisées en LF par le dépôt : les rétablir pour comparer.
