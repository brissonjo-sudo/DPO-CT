# Lancement de la troisième mesure du volet IA de la 0.2.9 (`b8ae22e`, grille révision 64)

Mesure **hors taux**, après les corrections CK1 et CK2. Cas **C33** (indicatif), **C34** et **C35** (bloquants
pour le ré-épinglage, règles 205 à 222), banque v23, **deux essais** chacun (6 sessions).

**Traçabilité.**
- **SHA exécuté** : `b8ae22e`, tête de la branche `claude/dpo-ct-0.2.9-cartes-ia` (PR n° 12, non fusionnée).
  **Grille annoncée au lancement** : révision 64 (règles 1 à 222), inchangée depuis la mesure précédente.
  Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux deux essais, modèle
  `claude-sonnet-5-5` (comparaison indicative, règle 18), comme pour les trois mesures précédentes.
- **Décision de lancer** : accord de l'utilisateur, le 2026-12-22.

**Exécution.** `CAS="C33 C34 C35" run_mesure.sh b8ae22e <dossier>/essai-N <dépôt>`, deux essais l'un
après l'autre, dossiers de sortie hors du dépôt et du profil utilisateur. Lanceur inchangé. Extraction :
`traces_stream.py` (masque le profil), `gzip -n` des flux, `runs.tar.gz` conservé.

**Contrôles des sessions.** 6 sessions `success`, `exit=0`, `LOT COMPLET` aux deux essais ; `traces/cas.json`,
copie du skill et sources de C34 et C35 identiques au commit mesuré ; sources lues dans la trace ; stderr vide ;
aucune erreur d'outil.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute
notation, sur les fichiers du poste de mesure, flux non compressés. Les fichiers texte produits par
l'extracteur y avaient des fins de ligne Windows, que le dépôt normalise en LF : pour les comparer,
rétablir ces fins de ligne ; pour les flux, décompresser le `.gz`.
