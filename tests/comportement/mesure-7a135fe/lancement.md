# Lancement de la mesure complète de `7a135fe`

Protocole des mesures précédentes, grille **révision 9** (`../grille.md`) :
deux essais isolés par cas ; C01 à C12 pour le taux ; C13 (source partielle)
hors taux et bloquant pour l'autorisation de ré-épingler ; C14 (source
figée) hors taux et non bloquant.

- Skill mesuré : `7a135fe` (causes bloquantes de `e789ab2` corrigées :
  fiche du registre des violations, éléments pour retrouver des images,
  ligne de régime).
- Lancement : `run_mesure.sh 7a135fe <dossier>/essai-N <dépôt>`, deux fois
  en parallèle, dossiers de sortie vides, sorties hors du dépôt puis copiées
  ici. Banque lue au SHA (`traces/cas.json`).
- Extraction : `PYTHONUTF8=1 python3 traces_stream.py <chemin absolu de
  l'essai>`, puis `gzip -n` des flux ; `runs/` supprimé, `runs.tar.gz`
  conservé (aucun `interne/`).
- Confidentialité : aucun nom d'utilisateur ni chemin de profil ni chemin
  du conteneur dans les fichiers versés.

## Plate-forme (révision 9, règle 18)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, `claude-sonnet-5-5`, conteneur de session distante : plate-forme
de référence. Comparaison **stricte** avec `e789ab2`, `1e5e6d2` et `2862a6a`.
Début des deux essais : 2026-12-12T08:20:40Z.

## Statut

Essais 1 et 2 : 14 sessions sur 14 chacun, `exit=0`, contrôle du lot :
`LOT COMPLET`. Fichiers `outils/` : 12 par essai.

## Incidents

Aucun.
