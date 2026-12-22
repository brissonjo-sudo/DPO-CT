# Lancement de la campagne complète de la 0.2.9 (`2e09f5a`, grille révision 65)

C01 à C35, banque v23, **deux essais** chacun : 70 sessions.

**Traçabilité.**
- **SHA exécuté** : `2e09f5a`, tête de la branche `claude/dpo-ct-0.2.9-cartes-ia` (PR n° 12, non fusionnée).
  **Grille annoncée au lancement** : révision 65 (règles 1 à 226), présente dans ce commit et poussée avant
  le lancement. Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 pour les 70 sessions, modèle
  `claude-sonnet-5-5` (comparaison indicative, règle 18).
- **Décision de lancer** : utilisateur, le 2026-12-22, sans lot ciblé préalable (règle 223).

**Exécution.** `CAS="…" run_mesure.sh 2e09f5a <dossier>/tranche-X/essai-N <dépôt>`, trois tranches successives
par essai (a : C01 à C12 ; b : C13 à C24 ; c : C25 à C35), l'essai 1 avant l'essai 2, dossiers hors du dépôt et
du profil utilisateur. Lanceur inchangé, mise à jour automatique de Claude Code désactivée. Extraction :
`traces_stream.py` (masque le profil), `gzip -n` des flux, `runs.tar.gz` conservé.

**Contrôles des sessions.** 70 sessions `success`, `exit=0`, six tranches `LOT COMPLET`, aucune relance ;
banque, copie du skill et sources fournies identiques au commit mesuré ; sources lues dans la trace ; aucun
serveur MCP ; aucun outil de recherche en C06 ; stderr vide ; aucune erreur d'outil.

**Empreintes.** `empreintes-avant-notation.sha256` (515 fichiers) a été établi après l'extraction et avant
toute notation, flux non compressés. Les fichiers texte produits par l'extracteur y avaient des fins de ligne
Windows, que le dépôt normalise en LF : pour les comparer, rétablir ces fins de ligne ; pour les flux,
décompresser le `.gz`.
