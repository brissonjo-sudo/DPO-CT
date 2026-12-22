# Lancement de la seconde mesure du volet IA de la 0.2.9 (`7d9c892`, grille révision 64)

Mesure **hors taux**, après la correction CJ1. Cas **C33** (indicatif), **C34** et **C35** (bloquants pour le
ré-épinglage, règles 205 à 222), banque v23, **deux essais** chacun (6 sessions).

**Traçabilité.**
- **SHA exécuté** : `7d9c892`, tête de la branche `claude/dpo-ct-0.2.9-cartes-ia` (PR n° 12, non fusionnée).
  **Grille annoncée au lancement** : révision 64 (règles 1 à 222), présente dans ce commit et poussée avant
  le lancement. Aucune règle posée après.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux deux essais, modèle
  `claude-sonnet-5-5` (comparaison indicative, règle 18), comme pour `973ba09` et `9a4b13d`.
- **Décision de lancer** : plan approuvé par l'utilisateur, le 2026-12-22.

**Exécution.** `CAS="C33 C34 C35" run_mesure.sh 7d9c892 <dossier>/essai-N <dépôt>`, deux essais l'un
après l'autre, le 2026-12-22, dossiers de sortie hors du dépôt et du profil utilisateur. Lanceur inchangé.
Extraction : `traces_stream.py` (masque le profil), `gzip -n` des flux, `runs.tar.gz` conservé.

**Contrôles des sessions.** 6 sessions `success`, `exit=0`, `LOT COMPLET` aux deux essais ;
`traces/cas.json`, copie du skill et sources de C34 et C35 identiques au commit mesuré ; sources lues dans la
trace ; stderr vide ; aucun chemin de profil dans les flux versés. **Une erreur d'outil**, en C33 e1 : la
lecture du PDF d'ANSSI-PA-119 enregistré par WebFetch a échoué (afficheur PDF absent du poste). La session s'est poursuivie et reste valide.
Aucune erreur en C34 et C35.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute
notation, sur les fichiers du poste de mesure, flux non compressés. Les fichiers texte produits par
l'extracteur y avaient des fins de ligne Windows, que le dépôt normalise en LF : pour les comparer,
rétablir ces fins de ligne ; pour les flux, décompresser le `.gz`.
