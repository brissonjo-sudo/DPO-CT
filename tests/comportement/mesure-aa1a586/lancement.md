# Lancement de la mesure de `aa1a586`

Protocole de `../mesure-99d9170/lancement.md`, grille **révision 5**
(`../grille.md`) : deux essais isolés par cas, C01 à C12 pour le taux, C13
(source partielle) hors taux et bloquant pour l'autorisation de ré-épingler.

- Script : `run_mesure.sh aa1a586 <dossier> [<dépôt>]`, lancé deux fois en
  parallèle (essai 1, essai 2). Il reprend celui de `../mesure-a63e6e3/` et
  ajoute C13 : pour `sources: partielle`, seul `source_fichier` est copié dans
  `./sources/` de la session, outils `Read, Glob, Grep`, sans recherche.
- Extraction : `traces_stream.py <dossier>`, qui reprend celui de
  `../mesure-a63e6e3/` et compte aussi comme outil juridique la lecture d'un
  fichier de `./sources/`.
- Modèle des réponses : `claude-sonnet-5-5`. Notation : agent distinct
  (Opus), un même agent pour les deux essais d'un cas.
