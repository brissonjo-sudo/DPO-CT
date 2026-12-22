# Lancement de la mesure du volet IA de `9a4b13d` (v0.2.9, grille révision 63)

Première mesure de la 0.2.9, **hors taux**, après les corrections CH1 à CH5. Cas **C33** (indicatif),
**C34** et **C35** (bloquants pour le ré-épinglage, règles 205 à 219), banque v23, **deux essais** chacun
(6 sessions).

**Traçabilité.**
- **SHA exécuté** : `9a4b13d`, tête de la branche `claude/dpo-ct-0.2.9-cartes-ia` (PR n° 12, non fusionnée).
  **Grille annoncée au lancement** : révision 63 (règles 1 à 219), présente dans ce commit. Aucune règle
  posée après le lancement.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux deux essais, modèle
  `claude-sonnet-5-5` (comparaison indicative, règle 18), comme pour `973ba09`.
- **Décision de lancer** : l'utilisateur, le 2026-12-22.

**Exécution.** `CAS="C33 C34 C35" run_mesure.sh 9a4b13d <dossier>/essai-N <dépôt>`, deux essais l'un
après l'autre, le 2026-12-22, dossiers de sortie hors du dépôt et du profil utilisateur. Lanceur identique
à celui de `973ba09`. Extraction : `traces_stream.py` (masque le profil), `gzip -n` des flux,
`runs.tar.gz` conservé.

**Contrôles des sessions.** 6 sessions `success`, `exit=0`, `LOT COMPLET` aux deux essais ;
`traces/cas.json`, copie du skill et sources de C34 et C35 identiques au commit mesuré ; sources lues dans la
trace ; aucun appel d'outil en erreur ; stderr vide ; aucun chemin de profil dans les flux versés.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute
notation, sur les fichiers du poste de mesure, flux non compressés. Les fichiers texte produits par
l'extracteur y avaient des fins de ligne Windows, que le dépôt normalise en LF : pour les comparer,
rétablir ces fins de ligne ; pour les flux, décompresser le `.gz`.
