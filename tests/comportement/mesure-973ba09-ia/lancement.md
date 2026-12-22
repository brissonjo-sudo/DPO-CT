# Lancement de la mesure du volet IA de `973ba09` (grille révision 62)

Première mesure du volet IA de la 0.2.8, **hors taux**. Cas **C33** (indicatif), **C34** et **C35**
(bloquants pour le ré-épinglage, règles 205 à 212), banque v23, **deux essais** chacun (6 sessions).

**Traçabilité.**
- **SHA exécuté** : `973ba09` (fusion de la 0.2.8 dans `main`). **Grille annoncée au lancement** :
  révision 62 (règles 1 à 212), présente dans ce commit. Aucune règle posée après le lancement.
- **Plate-forme** : Windows 11 (Git Bash), Claude Code 2.1.351 aux deux essais, modèle
  `claude-sonnet-5-5` (comparaison indicative, règle 18).
- **Décision de lancer** : l'utilisateur, le 2026-12-22.

**Exécution.** `CAS="C33 C34 C35" run_mesure.sh 973ba09 <dossier>/essai-N <dépôt>`, deux essais l'un
après l'autre, le 2026-12-22, dossiers de sortie hors du dépôt et du profil utilisateur. Extraction :
`traces_stream.py` (masque le profil), `gzip -n` des flux, `runs.tar.gz` conservé.

**Contrôles des sessions.** 6 sessions `success`, `exit=0`, `LOT COMPLET` aux deux essais ;
`traces/cas.json` identique à `git show 973ba09:tests/comportement/cas.json` ; copie du skill identique à
`git archive 973ba09 SKILL.md references assets` ; sources de C34 et C35 identiques aux fichiers
versionnés et lues dans la trace ; aucun appel d'outil en erreur ; stderr vide ; aucun chemin de profil
dans les flux versés.

**Empreintes.** `empreintes-avant-notation.sha256` a été établi après l'extraction et avant toute
notation, sur les fichiers du poste de mesure, flux non compressés. Les fichiers texte produits par
l'extracteur y avaient des fins de ligne Windows, que le dépôt normalise en LF : pour les comparer,
rétablir ces fins de ligne ; pour les flux, décompresser le `.gz`.
