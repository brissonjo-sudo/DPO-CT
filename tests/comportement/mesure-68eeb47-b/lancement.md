# Lancement de la mesure de confirmation de `68eeb47` (second lot)

Protocole des mesures précédentes, grille **révision 9** (`../grille.md`) :
deux essais isolés par cas ; C01 à C12 pour le taux ; C13 (source partielle)
hors taux et bloquant pour l'autorisation de ré-épingler ; C14 (source
figée) hors taux et non bloquant.

- Skill mesuré : `68eeb47`, **second lot** (mesure de confirmation du
  même commit que `../mesure-68eeb47/`, contenu du skill identique).
- Lancement : `run_mesure.sh 68eeb47 <dossier>/essai-N <dépôt>`, deux fois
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
de référence. Comparaison **stricte** avec le premier lot de `68eeb47`, avec `4f099a8`, `7a135fe`, `e789ab2`, `1e5e6d2` et `2862a6a`.
Début : essai 2 le 2026-12-12T09:18:12Z ; essai 1 relancé le 2026-12-12T21:39:31Z (voir Incidents).

## Statut

Essais 1 et 2 : 14 sessions sur 14 chacun, `exit=0`, contrôle du lot :
`LOT COMPLET`. Fichiers `outils/` : 12 (essai 1 : C06 et C08 sans appel d'outil) et 11 (essai 2 : C06, C07 et C08 sans appel d'outil).

## Incidents

- Premier lancement de l'essai 1 (2026-12-12T09:18:12Z, en parallèle de
  l'essai 2) : la session C11 s'est terminée sur la limite d'usage du
  compte (`is_error: true`, message de limite) ; contrôle du lot : `LOT
  REFUSÉ`. Ce lot n'est pas versé et aucune de ses réponses n'est notée.
- L'essai 1 a été relancé en entier, dans un dossier vide, après la levée
  de la limite (2026-12-12T21:39:31Z), même commit et même plate-forme :
  `LOT COMPLET`. L'essai 2 (`LOT COMPLET`) est conservé ; aucune de ses
  réponses ne porte de message de limite.
