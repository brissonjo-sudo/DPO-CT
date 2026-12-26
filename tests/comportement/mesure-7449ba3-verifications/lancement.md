# Lancement des vérifications restantes de l'exception (`7449ba3`, grille révision 75)

Skill du commit `7449ba3` ; banque v25, lanceur et grille du commit `0647843`, poussé avant le lancement. Règles 275 à 279.

- `cas-restants/` : C14 à C33, un essai, skill seul (20 sessions).
- `nouveaux-skill-seul/` : C37 à C42, C44 à C47, trois essais, skill seul (30 sessions).
- `nouveaux-dans-plugin/` : les mêmes dix cas, plus C03 et C13, trois essais, dans une copie du plugin 1.5.4 où seul `dpo-ct` est
  remplacé (36 sessions). Assemblage : `assembler.py` ; empreintes : `plugin.sha256`. L'ajout du plugin a été isolé en comparant la
  version installée à sa source, puis replacé à la même ancre. Connecteur Légifrance non chargé. Le plugin installé n'est pas modifié.

**Plate-forme.** Windows 11 (Git Bash), Claude Code 2.1.351, `claude-sonnet-5-5` pour les 86 sessions. Deux files en même temps.
**Décision de lancer** : utilisateur, le 2026-12-24.

**Contrôles.** 86 sessions `success`, sept lots `LOT COMPLET`, aucune relance, aucune erreur d'outil, stderr vide ; banque, skill et plugin
identiques à leur référence ; `dpo-ct` activé dans les 36 sessions du plugin, `recherche-juridique` dans 35 appels.

**Fixés avant le lancement** : `analyse.py`, sha256 `a935e9c834046ddba3fcb6a5781c67ca8afc496173894110cdd6da432d7ac024`.
**Écrits pendant les essais, avant toute lecture des réponses** : consignes `de933aaf1220ac8d196454647a45ad81ce13199bc6de5a08243b441a90546c15` (Y) et
`e4969661882955d96333435ad167569937b22fbafda533bab495f9b66b3b6e42` (Z), tirage `lot.py`.

**Notation à l'aveugle** des dix cas : neuf réponses par cas, lettres A à I tirées au sort, numéros de version masqués ; les trois réponses du plugin
1.5.4 sont celles de `28e0914`. Clé scellée avant la notation : sha256 `37cd3537742842ecd1aebb186aa2efeede63e018ab0d239cac6aaacd5a2d54c6`.

**Empreintes.** `empreintes-avant-notation.sha256` : avant toute notation, flux non compressés, dossiers de travail `r`, `a` et `p`.
Fins de ligne normalisées en LF par le dépôt.
