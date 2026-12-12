# Lancement de la mesure de `cc33546`

Protocole de `../mesure-e32e0ad/lancement.md`, grille **révision 6**
(`../grille.md`) : deux essais isolés par cas, C01 à C12 pour le taux, C13
(source partielle) hors taux et bloquant pour l'autorisation de ré-épingler.

- Scripts de référence : `../outils/run_mesure.sh` et
  `../outils/traces_stream.py`, tels qu'au commit `cc33546`, sans
  modification.
- Lancement : `run_mesure.sh cc33546 <dossier>/essai-N "C:/…/worktree"`,
  deux fois en parallèle (essai 1, essai 2), depuis Git Bash, avec le dépôt en
  chemin `C:/...` (worktree temporaire à `cc33546`).
- Contrôles avant de laisser tourner : les fichiers `C01-prompt.txt` et
  `C13-prompt.txt` des deux essais contiennent bien le message du cas ; aucune
  copie `runs/*/skill/references/` ne contient de dossier `interne/` (vérifié
  aussi dans `runs.tar.gz` : 289 entrées par essai, aucune sous `interne/`).
- Extraction : `PYTHONUTF8=1 python traces_stream.py <essai>`, puis
  compression des `traces/*-stream.jsonl`. Le dossier `runs/` est supprimé ;
  son archive `runs.tar.gz` est conservée avec `plateforme.txt`.
- Plate-forme (`essai-N/plateforme.txt`) : Windows 11, Git Bash
  (`MINGW64_NT-10.0-26300`), Claude Code `2.1.332` installé par winget,
  Python 3.14. Début des deux essais : 2026-12-11T19:05:21Z.
- Modèle des réponses : `claude-sonnet-5-5` (26 sessions sur 26 d'après
  l'initialisation des flux). Notation : à faire, non commencée.

## Statut

Essais 1 et 2 : 13 sessions sur 13 chacun, `exit=0`, résultat `success`,
`is_error: false`, stderr vide. Tous les cas reçoivent `Read, Glob, Grep,
WebFetch`, sauf C06 et C13 (`Read, Glob, Grep`) ; aucun serveur MCP.

Fichiers `outils/` : 9 dans l'essai 1 (sans C06, C07, C08 ni C13), 11 dans
l'essai 2 (sans C06 ni C08). Constat brut, non noté : dans l'essai 1, la
session C13 ne lit pas `./sources/C13-rgpd-art33-1.txt` ; dans l'essai 2, elle
le lit.

## Incidents

Aucun pendant l'exécution. Une trace JSON (`essai-2/traces/C10.json`)
contient un chemin absolu du poste : un appel `Glob` y a reçu un chemin au
format Windows (`C:\\Users\\…`), que le nettoyage de `traces_stream.py` ne
remplace pas. Laissée telle quelle, comme les flux bruts compressés
(`*-stream.jsonl.gz`), pour garder la sortie du script de référence.

**Correction (2026-12-11, notation)** : la session C13 de l'essai 1 a bien lu
`./sources/C13-rgpd-art33-1.txt` (appel 2 de la trace, même empreinte qu'à
l'essai 2). Le constat ci-dessus venait de l'extraction : le filtre de
`traces_stream.py` ne reconnaissait pas le chemin Windows `sources\`. Le
script de `../outils/` est corrigé, et `essai-1/outils/C13-outils.md` a été
reconstitué depuis le flux brut.
