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

## Exécution (2026-12-26)

29 sessions `success` en 7 min 54 s, trois lots `LOT COMPLET`, aucun refus ni relance ; Windows 11 (Git Bash), Claude Code 2.1.351,
`claude-sonnet-5-5` servi partout. Aucun serveur MCP, aucune erreur d'outil, stderr vide, lectures limitées au dossier de chaque session, source
lue dans toutes les sessions qui en ont une. Coût affiché : 10,04 $.

**Encodage.** Sous Windows, l'option `-I` de Python ignore `PYTHONUTF8` : 85 fichiers extraits (`outils/`, `reponses/`, `traces/Cxx.json`) sont
sortis en cp1252. Versés tels quels au commit `9f05414`, puis remplacés avant toute notation par la même extraction refaite en UTF-8 depuis les
flux scellés : textes identiques, seul l'encodage change. Leurs empreintes scellées valent pour les octets d'origine, au commit `9f05414` et
sur le poste ; celles des 29 flux se vérifient après décompression.

**Lot des correcteurs** : grille arrêtée à la règle 236, cas sans leur origine, numéros de version masqués, consigne scellée avant le lancement.

## Vérification de la chaîne de preuve (après la notation)

Ajoutée à la demande de la contre-relecture de `3849c32`. `python notation/verifier.py`, hors réseau, contrôle : les empreintes scellées, dont
celles des 29 flux décompressés ; les 85 textes, extraits de nouveau depuis ces flux ; le lot remis aux correcteurs, reconstruit ;
les notations et les pièces fixées avant le lancement ; l'absence de profil d'utilisateur, d'adresse de messagerie courante et de jeton dans les
fichiers, flux et archives. Cette dernière recherche se fait par motifs : elle n'exclut pas toute donnée personnelle.

`notation/empreintes-lot-correcteurs.sha256` a été **établi après la notation**, depuis le dossier en lecture seule remis aux correcteurs ; il ne
vaut donc pas scellement préalable. Au prochain lot, il est à sceller avant la notation.

Banque, grille et extracteur viennent de `notation/references-3b3567b.tar.gz` (`git archive` du commit mesuré) : le contrôle reste valable
quand le dépôt évolue. `tests/test_preuves_lot1.py` le joue en CI, avec un témoin négatif (réponse et notation altérées).
