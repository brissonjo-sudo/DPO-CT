# Lancement de la mesure de `1e5e6d2`

Protocole de `../mesure-c7c7ff5/lancement.md`, grille **révision 7**
(`../grille.md`) : deux essais isolés par cas, C01 à C12 pour le taux, C13
(source partielle) hors taux et bloquant pour l'autorisation de ré-épingler.

- Scripts de référence : `../outils/run_mesure.sh` et
  `../outils/traces_stream.py`, tels qu'au commit `1e5e6d2`, sans
  modification.
- Lancement : `run_mesure.sh 1e5e6d2 <dossier>/essai-N <dépôt>`, deux fois en
  parallèle (essai 1, essai 2), depuis un clone du dépôt à `1e5e6d2`, sorties
  hors du dépôt puis copiées ici.
- Contrôles avant de laisser tourner : les fichiers `C01-prompt.txt` et
  `C13-prompt.txt` des deux essais contiennent bien le message du cas ; aucune
  copie `runs/*/skill/` ne contient de dossier `interne/` (vérifié aussi dans
  `runs.tar.gz` : 289 entrées par essai, propriétaire `0/0`).
- Extraction : `PYTHONUTF8=1 python3 traces_stream.py <essai>`, puis
  compression des `traces/*-stream.jsonl` (`gzip -n`). Le dossier `runs/` est
  supprimé ; son archive `runs.tar.gz` est conservée avec `plateforme.txt`.
- Confidentialité : aucun fichier ne contient de nom d'utilisateur ni de
  chemin de profil personnel.
- Modèle des réponses : `claude-sonnet-5-5` (26 sessions sur 26 d'après
  l'initialisation des flux). Notation : trois correcteurs (C01 à C04, C05 à
  C08, C09 à C13), chacun pour les deux essais de ses cas.

## Plate-forme — écart de protocole (révision 6, règle 10)

`essai-N/plateforme.txt` : **Linux** (`6.18.44`, x86_64), Claude Code
**2.1.346**, conteneur de session distante. Début des deux essais :
2026-12-12T05:12:09Z.

Les mesures `aa1a586` à `c7c7ff5` ont tourné sous Windows 11 (Git Bash),
Claude Code 2.1.332. Le poste de mesure était hors ligne ; l'auteur a demandé
de mesurer sans l'attendre. La plate-forme et la version diffèrent : toute
comparaison de cette mesure avec `aa1a586` à `c7c7ff5` est **indicative**
(règle 10).

## Statut

Essais 1 et 2 : 13 sessions sur 13 chacun, `exit=0`, résultat `success`,
`is_error: false`, stderr vide. Tous les cas reçoivent `Read, Glob, Grep,
WebFetch`, sauf C06 et C13 (`Read, Glob, Grep`) ; aucun serveur MCP. Dans les
deux essais, C13 lit `./sources/C13-rgpd-art33-1.txt`.

Fichiers `outils/` : 11 par essai. Ni C06 (aucun outil juridique) ni C08
(aucun appel de `WebFetch` ni lecture de source dans les deux essais).

## Incidents

Aucun.
