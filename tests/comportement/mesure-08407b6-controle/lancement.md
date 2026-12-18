# Lancement du contrôle quinquies de `08407b6` (grille révision 55)

Contrôle quinquies, **hors score et hors taux**, préalable au lot de 34 essais (règles 173 à
190). Cas **C22, C28, C25, C16 et C32** (formes visées), **C18 et C27** (témoins), banque
**v20**, **trois essais** chacun (21 sessions).

**Traçabilité.**
- **SHA exécuté** : `08407b6`. **Grille annoncée au lancement** : révision 55 (règles 1 à 190),
  fixée avant le lancement. Les sessions lisent la banque v20.
- **Contenu du skill** : `SKILL.md`, `references/` et `assets/` identiques à ceux de `c43ea49`
  et de `3de4388` (le diff de `14d1f50` à `08407b6` ne touche aucun fichier du skill).
- **Résultat attendu fixé avant le lancement** : règles 185 à 190 (G560, G561, G562 et G564
  tranchés selon les lectures retenues par l'utilisateur ; témoin de C16 par C16 ou C32 ;
  seuil inchangé).
- **Décisions** : sur délégation de l'utilisateur, non arbitrages de l'auteur.
- **Plate-forme (écart avec la règle 18)** : Windows 11 (Git Bash, `MINGW64_NT-10.0-26300`),
  Claude Code **2.1.351** aux trois essais, modèle `claude-sonnet-5-5`. La plate-forme de
  référence est Linux avec 2.1.347 : la comparaison avec le contrôle quater de `3de4388` est
  **indicative**, non stricte.

**Exécution.**
- `CAS="C22 C28 C25 C16 C32 C18 C27" run_mesure.sh 08407b6 <dossier>/essai-N <dépôt>`, trois
  essais l'un après l'autre, le 2026-12-18, dossiers de sortie hors du profil utilisateur.
- Extraction : `traces_stream.py` (masque le dossier de profil dans le flux avant l'empreinte),
  puis `gzip -n` des flux. `runs/` n'est pas versé, `runs.tar.gz` est conservé.

**Contrôles des sessions.**
- Les 21 sessions sont `success`, `exit=0`, `LOT COMPLET` aux trois essais.
- `traces/cas.json` est identique à `git show 08407b6:tests/comportement/cas.json`.
- La copie du skill de chaque session est identique à `git archive 08407b6 SKILL.md references
  assets` ; les sources sont identiques aux sources versionnées (fichier par fichier).
- Aucun appel d'outil en erreur, stderr vide, aucune lecture de `references/interne/`, aucun
  chemin de profil dans les flux versés.
