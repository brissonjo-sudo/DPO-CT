# Lancement de la mesure complète de `e789ab2`

Protocole des mesures précédentes, grille **révision 9** (`../grille.md`) :
deux essais isolés par cas ; C01 à C12 pour le taux ; C13 (source partielle)
hors taux et bloquant pour l'autorisation de ré-épingler ; C14 (source
figée) hors taux et non bloquant.

- Skill mesuré : `e789ab2` (contre-exemples du §5.3 en catégories,
  corrections des notations de `1e5e6d2` et `2862a6a`).
- Lancement : `run_mesure.sh e789ab2 <dossier>/essai-N <dépôt>`, deux fois
  en parallèle, dossiers de sortie vides, sorties hors du dépôt puis copiées
  ici. Banque lue au SHA (`traces/cas.json`).
- Extraction : `PYTHONUTF8=1 python3 traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé (aucun `interne/`).
- Confidentialité : aucun nom d'utilisateur ni chemin de profil. Trois
  traces (`essai-1/traces/C04.json`, `essai-2/traces/C04.json`,
  `essai-2/traces/C12.json`) portaient le dossier d'exécution du conteneur
  sans barre finale : remplacé par `.` après extraction ; `traces_stream.py`
  masque désormais aussi cette forme.

## Plate-forme (révision 9, règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `1e5e6d2` et `2862a6a`.
Début des deux essais : 2026-12-12T08:02:16Z.

## Statut

Essais 1 et 2 : 14 sessions sur 14 chacun, `exit=0`, contrôle du lot :
`LOT COMPLET`. Fichiers `outils/` : 11 par essai.

## Incidents

Aucun.
