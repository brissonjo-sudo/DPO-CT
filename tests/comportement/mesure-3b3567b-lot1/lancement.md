# Lancement du lot 1 de la 0.2.10 (`3b3567b`, grille révisions 78 à 81)

**Décision de lancer** : utilisateur, le 2026-12-26, pour le lot 1 seulement, puis pour l'exécution sur son poste Windows (la machine
distante n'est pas connectée à Claude Code). Les lots 2 et 3 ne sont pas autorisés.

- **Skill, banque v27, sources, lanceur et grille** : commit `3b3567bc599b8c5e8ebee984dc70a078eeecb1dc` de `main` (0.2.10). Aucune règle posée après.
- **Lot** (règle 294) : C02, C07, C41, C42 et C45, trois essais ; C21, C25 et C51 à C55, deux essais ; 29 sessions, `claude-sonnet-5-5`.
- **Exécution** : `campagne.sh`, étapes `prevol`, `essais`, `traces`. `manifeste.txt`, écrit par le prévol, est versé avant le premier appel.
  Mise à jour automatique désactivée. Un lot refusé n'est pas relancé sans décision.
- **Avant le lancement**, deux appels d'essai depuis la machine distante ont échoué à la connexion, sans réponse du modèle.

**Fixés avant le lancement** (règle 305) : empreintes dans `notation/avant-lancement.sha256` (consigne des correcteurs, script d'analyse,
`campagne.sh`).

**Notation** : deux correcteurs indépendants, modèles d'IA, sans la version mesurée ni les corrections faites. Le plus sévère compte.
