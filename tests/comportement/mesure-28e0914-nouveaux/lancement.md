# Lancement de la seconde comparaison sur les cas nouveaux (`28e0914`, grille révision 70)

Banque v25, deux versions, **trois essais** : 60 sessions comparées (C37 à C42, C44 à C47) et 6 de non-régression (C36 et C43,
version corrigée seule). Règles 250 à 255.

- `corrigee/` : skill du commit `28e0914` (v0.2.9, CP1 à CP4). `plugin-1.5.4/` : plugin installé, surcharge comprise, figé par
  `traces/plugin.sha256`, identique à celui de `d19583c` et à la copie du poste ; connecteur Légifrance non chargé.
- **Banque, lanceur et grille** : `28e0914`, poussé avant le lancement. Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351, `claude-sonnet-5-5` pour les 66 sessions.
- **Mise au point avant le gel** : deux sessions par cas sur C36 et C43 seulement, à `f2ea9cc` (`mise-au-point/`), hors mesure.
- **Décision de lancer** : utilisateur, le 2026-12-23.

**Contrôles.** 66 sessions `success`, six lots `LOT COMPLET`, aucune relance, aucune erreur d'outil, stderr vide ; banque,
skill et plugin identiques à leur référence. Dans les trente sessions du plugin, `dpo-ct` et `recherche-juridique` activés.

**Empreintes.** `empreintes-avant-notation.sha256` : établi après l'extraction et avant la notation, flux non compressés, dossiers
de travail `a` (corrigée) et `c` (plugin). Fins de ligne normalisées en LF par le dépôt.

**Notation à l'aveugle.** Six réponses par cas, lettres A à F tirées au sort, numéros de version masqués. Pour C36 et C43, les
réponses du plugin sont celles de `d19583c`. Clé scellée avant la notation : sha256 `4318f21e430905b3173f66ecff94893032ec117a019c0f0a2fec8876e68228ab`. Script d'analyse écrit avant le
lancement : sha256 `aea57645645c4d9c13deb136cfaab811b763933442091efb1308a0581503dd91`.
