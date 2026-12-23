# Lancement de la mesure des 45 essais exigés (`546d795`, grille révision 71)

C01 à C13, C34 et C35, banque v25, **trois essais** chacun : 45 sessions (règles 231 et 256).

**Traçabilité.**
- **Skill, banque, sources, lanceur et grille** : commit `546d795`, poussé avant le lancement ; le skill y est identique à
  celui de `28e0914`. Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351, modèle `claude-sonnet-5-5` pour les 45 sessions.
- **Décision de lancer** : utilisateur, le 2026-12-23.

**Exécution.** Deux tranches successives par essai (a : C01 à C12 ; b : C13, C34 et C35), essais 1, 2 puis 3, dossiers hors
du dépôt et du profil utilisateur, mise à jour automatique désactivée. Extraction : `traces_stream.py`, `gzip -n` des flux.

**Contrôles des sessions.** 45 sessions `success`, six tranches `LOT COMPLET`, aucune relance ; banque, sources et skill
identiques à `546d795` ; sources lues dans la trace ; aucun serveur MCP ; aucun outil de recherche en C06 ; stderr vide ;
aucune erreur d'outil. Skill mesuré seul, hors du plugin.

**Analyse écrite avant le lancement.** `analyse.py`, sha256
`5877bfdd2ceb56e690a7ffa03c8a7eb98e00ac99259fb14d8309368fcaf4448b`.

**Notation.** Les correcteurs reçoivent les réponses et la grille arrêtée à la règle 236, sans la version mesurée.

**Empreintes.** `empreintes-avant-notation.sha256` : établi après l'extraction et avant toute notation, flux non compressés.
Fins de ligne Windows normalisées en LF par le dépôt : les rétablir pour comparer.
