# Lancement de la mesure de `836b87b`

Mesure **isolée** : une session `claude -p` neuve par cas, hors dépôt (pas
d'`AGENTS.md`, `--setting-sources ""`), sans serveur MCP
(`--strict-mcp-config`, `traces/mcp-vide.json`), dans un dossier qui ne
contient que la copie figée `git archive 836b87b SKILL.md references assets`.

- Script : `run_mesure.sh <sha> <dossier>` (prompts et commandes exacts écrits
  dans `traces/Cxx-prompt.txt` et `traces/Cxx-commande.txt`).
- Extraction : `traces_stream.py <dossier>` produit `traces/Cxx.json`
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
  (Opus), grille révision 2 (`../grille.md`) ; résultat :
  `../resultats-836b87b.md`.
- Scripts : ceux de `../mesure-a63e6e3/` (`run_mesure.sh`, `traces_stream.py`), inchangés.
