# Lancement de la mesure de `99d9170`

Mesure **isolée** : une session `claude -p` neuve par cas, hors dépôt (pas
d'`AGENTS.md`, `--setting-sources ""`), sans serveur MCP
(`--strict-mcp-config`, `traces/mcp-vide.json`), dans un dossier qui ne
contient que la copie figée `git archive 99d9170 SKILL.md references assets`.

- Script : `run_mesure.sh <sha> <dossier>` (prompts et commandes exacts écrits
  dans `traces/Cxx-prompt.txt` et `traces/Cxx-commande.txt`).
- Extraction : `traces_stream.py <dossier>` (par essai) produit `traces/Cxx.json`
  (initialisation, appels, empreinte du flux), `outils/Cxx-outils.md`
  (résultats intégraux des outils juridiques, source de ce qui est « reçu »)
  et `reponses/Cxx.md` (texte final de la session).
- Flux bruts : `traces/Cxx-stream.jsonl.gz` (`gzip -d` ; le SHA-256 de
  `Cxx.json` porte sur le flux décompressé).
- Outils : `Read, Glob, Grep` pour C06 ; `+ WebFetch` pour les autres cas.
  Légifrance répond 403 à WebFetch dans cet environnement, et le serveur
  Légifrance (authentifié) n'est pas disponible hors de la session
  principale : le CSI et la loi 78-17 ne peuvent pas être reçus.
- Modèle des réponses : `claude-sonnet-5-5`. Notation : agent distinct
  (Opus), grille révision 4 (`../grille.md`), un agent par groupe de cas, notant les deux essais (`notation-C01-C06.md`, `notation-C07-C12.md`) ; résultat :
  `../resultats-99d9170.md`.
- Scripts : ceux de `../mesure-a63e6e3/` (`run_mesure.sh`, `traces_stream.py`), inchangés.
- Deux essais (révision 3) : `run_mesure.sh 99d9170 <dossier>` lancé deux
  fois en parallèle, dossiers versés en `essai-1/` et `essai-2/` (24 sessions). Les
  traces `Cxx.json` gardent le chemin d'exécution d'origine (dossier
  temporaire de la session de mesure).
