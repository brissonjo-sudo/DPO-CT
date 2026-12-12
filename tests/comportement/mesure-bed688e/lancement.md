# Lancement de la mesure de `bed688e`

Protocole de `../mesure-aa1a586/lancement.md`, grille **révision 6**
(`../grille.md`) : deux essais isolés par cas, C01 à C12 pour le taux, C13
(source partielle) hors taux et bloquant pour l'autorisation de ré-épingler.

- Scripts de référence : `../outils/run_mesure.sh` et
  `../outils/traces_stream.py`, tels qu'au commit `bed688e`, sans
  modification.
- Lancement : `run_mesure.sh bed688e <dossier>/essai-N "C:/…/DPO-CT"`, deux
  fois en parallèle (essai 1, essai 2), depuis Git Bash, avec le dépôt en
  chemin `C:/...`. Avant de laisser tourner, j'ai vérifié que les fichiers
  `C01-prompt.txt` et `C13-prompt.txt` des deux essais contenaient bien le
  message du cas.
- Extraction : `PYTHONUTF8=1 python traces_stream.py <essai>`, puis
  compression des `traces/*-stream.jsonl`. Le dossier `runs/` est supprimé ;
  son archive `runs.tar.gz` est conservée avec `plateforme.txt`.
- Plate-forme (`essai-N/plateforme.txt`) : Windows 11, Git Bash
  (`MINGW64_NT-10.0-26300`), Claude Code `2.1.332` installé par winget,
  Python 3.14. Début des deux essais : 2026-12-11T18:13:18Z.
- Modèle des réponses : `claude-sonnet-5-5` (26 sessions sur 26 d'après
  l'initialisation des flux). Notation : à faire, non commencée.

## Statut

Essais 1 et 2 : 13 sessions sur 13 chacun, `exit=0`, résultat `success`,
`is_error: false`, stderr vide. Tous les cas reçoivent `Read, Glob, Grep,
WebFetch`, sauf C06 et C13 (`Read, Glob, Grep`) ; aucun serveur MCP. Dans les
deux essais, C13 lit `./sources/C13-rgpd-art33-1.txt`. Fichiers `outils/` :
11 dans l'essai 1 (sans C06 ni C08), 12 dans l'essai 2 (sans C06).

## Incidents

Aucun pendant cette mesure. Les deux incidents de `../mesure-aa1a586/`
(message utilisateur vide quand le dépôt est passé en `/c/...`, encodage
cp1252 de Python sous Windows) sont réglés dans les scripts de référence de
la révision 6. Les traces JSON, réponses et fichiers `outils/` ne
contiennent plus de chemin absolu du poste ; les flux bruts compressés
(`*-stream.jsonl.gz`) en contiennent encore, non modifiés pour garder leurs
empreintes sha256.
