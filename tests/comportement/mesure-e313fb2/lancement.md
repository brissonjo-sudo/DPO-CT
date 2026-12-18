# Lancement de la mesure de `e313fb2` (v0.2.7, corrections après `a6c1c50`)

Protocole des mesures précédentes, grille **révision 14** : la révision 10
(règle 20 comprise) fonde la qualification et l'autorisation de
ré-épingler (règle 23) ; règles 24 à 31 (K1, N60, ligne à trois états,
condition retirée d'une restitution abrégée, articles en bloc en « non
récupérées », lecture préalable à une décision). Le verdict en révision 9
est donné à part pour la comparaison historique. Deux essais isolés par
cas ; C01 à C12 pour le taux ; C13 hors taux et bloquant pour
l'autorisation de ré-épingler ; C14 et C15 hors taux et non bloquants.

- Skill mesuré : `e313fb2`, tête de la PR #9. Il applique, après la mesure
  de `a6c1c50`, les corrections décidées par l'auteur : un seul état par
  paragraphe, restitution non numérotée, conditions gardées dans une
  restitution abrégée, phrase « reçu » nominative, aucune lecture préalable
  à une décision (`CHANGELOG.md` [0.2.7]).
- Lancement : `run_mesure.sh e313fb2 <dossier>/essai-N <dépôt>`, **essai 2
  lancé après la fin de l'essai 1** (une seule commande séquentielle ; AM8
  de `a6c1c50`). Sessions de 20 à 76 s ; dossiers de sortie vides, sorties
  hors du dépôt puis copiées ici. Banque lue au SHA (`traces/cas.json`,
  15 cas).
- Extraction : `PYTHONUTF8=1 python3 -I traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé.
- Confidentialité : aucun nom d'utilisateur ni chemin de profil dans les
  fichiers versés.

## Plate-forme (règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `a6c1c50`, `fcd9834`, `9a04351`
et les deux lots de `68eeb47`. Début : essai 1 le 2026-12-13T17:44:59Z,
essai 2 le 2026-12-13T17:46:09Z, après la dernière session de l'essai 1
(67 s). Les deux lots sont complets (`LOT COMPLET`, 15 cas, `exit=0`).
