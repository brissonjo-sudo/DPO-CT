# Lancement de la comparaison sur les cas nouveaux (`d19583c`, grille révision 69)

C36 à C45, banque v24, trois versions, **trois essais** chacune : 90 sessions (règles 243 à 249).

**Traçabilité.**
- `corrigee/` : skill du commit `d19583c` (v0.2.9, `SKILL.md`, cartes et gabarits identiques à `6574450`).
- `0.2.3-seule/` : skill du commit `5b33862`, sans la surcharge du plugin.
- `plugin-1.5.4/` : plugin installé sur le poste, surcharge comprise, figé par `traces/plugin.sha256` ; connecteur
  Légifrance non chargé (règle 246).
- **Banque et lanceur** : `d19583c`, poussé avant le lancement. **Grille annoncée** : révision 69. Aucune règle posée
  après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351, modèle `claude-sonnet-5-5` pour les 90 sessions.
- **Décision de lancer** : utilisateur, le 2026-12-23.

**Exécution.** Neuf lots de dix cas, les trois versions à tour de rôle à chaque essai, hors dépôt et hors du profil
utilisateur, mise à jour automatique désactivée. `SKILL_SHA=<sha>` ou `PLUGIN_DIR=<copie figée>`.

**Contrôles des sessions.** 90 sessions `success`, neuf lots `LOT COMPLET`, aucune relance ; banque, skills et plugin
identiques à leur référence ; aucun serveur MCP ; stderr vide. Dans les trente sessions du plugin, `dpo-ct` et
`recherche-juridique` ont été activés. **Une erreur d'outil** : un PDF non lu en C37, essai 1 de la 0.2.3 seule ; la
session a continué, l'essai est gardé.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute notation, flux non
compressés, sous les dossiers de travail `a` (corrigée), `b` (0.2.3 seule) et `c` (plugin). Fins de ligne normalisées en
LF par le dépôt.

**Notation à l'aveugle.** Lettres A à I tirées au sort cas par cas, numéros de version masqués. Clé du tirage scellée
avant la notation : sha256 `4775509daf0ce107c1b2cc4456f7f3d4bac355b6634fef28de5fd0558bc638c3`. Script d'analyse écrit
avant la fin de la campagne : sha256 `848707c7892a266625b23c7b0dc03ac89d59e4b13c18ac24615877f8f9315af3`.
