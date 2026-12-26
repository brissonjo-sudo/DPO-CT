# Lancement de la nouvelle mesure des 45 essais exigés (`7449ba3`, grille révision 74)

C01 à C13, C34 et C35, banque v25, **trois essais** chacun : 45 sessions (règles 233 et 273).

**Traçabilité.**
- **Skill, banque, sources, lanceur et grille** : commit `7449ba3`, poussé avant le lancement (CQ1 à CQ4). Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351, modèle `claude-sonnet-5-5` pour les 45 sessions, comme à `546d795`.
- **Décision de lancer** : utilisateur, le 2026-12-24.

**Exécution.** Deux files en même temps (a : C01 à C12 ; b : C13, C34 et C35), essais 1, 2 puis 3 dans chacune ; à `546d795`, elles se
suivaient. Chaque session reste isolée. Dossiers hors du dépôt et du profil utilisateur, mise à jour automatique désactivée.

**Contrôles des sessions.** 45 sessions `success`, six tranches `LOT COMPLET`, aucune relance ; banque, sources et skill identiques à
`7449ba3` ; sources lues dans la trace ; aucun serveur MCP ; aucun outil de recherche en C06 ; stderr vide. **Une erreur d'outil** : en
C35, essai 1, le modèle a d'abord demandé la source à un mauvais chemin, puis l'a lue au bon. Session gardée. Skill mesuré seul.

**Fixés avant le lancement.** `analyse.py` (logique de `546d795`, seul le nom du lot change), sha256
`5ea94ad044758e2e161e6d2d093d4084e99cd3ea530e415773f67ec646f4d99f` ; consigne des correcteurs, sha256
`84858803bc7597976f0224bb4e0be317fd40ebd973cc984f24f72f90d6810493`.

**Notation.** Les correcteurs reçoivent les réponses, la grille arrêtée à la règle 236 et les lectures des règles 271 et 272, sans la
version mesurée ni les corrections faites.

**Empreintes.** `empreintes-avant-notation.sha256` : établi après l'extraction et avant toute notation, flux non compressés.
Fins de ligne Windows normalisées en LF par le dépôt : les rétablir pour comparer.
