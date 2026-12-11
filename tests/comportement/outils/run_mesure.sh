#!/usr/bin/env bash
# Usage : run_mesure.sh <sha> <dossier_sortie> [<dépôt>]
# Version de référence (grille révision 6) : chemins Windows (Git Bash), UTF-8, runs/ archivé, plate-forme notée.
# Révision 5 : ajoute C13 (sources=partielle : seul le fichier source_fichier est copié dans ./sources/, outils Read, Glob, Grep).
# Une session `claude -p` neuve par cas, hors dépôt, sans réglages ni serveur MCP.
set -u
SHA=$1; mkdir -p "$2"; OUT=$(cd "$2" && pwd); REPO=${3:-$(git rev-parse --show-toplevel)}
export PYTHONUTF8=1
PY=${PYTHON:-python3}
# Sous Git Bash, Python Windows ne lit pas les chemins /c/... : chemin mixte C:/...
if command -v cygpath >/dev/null 2>&1; then REPOPY=$(cygpath -m "$REPO"); else REPOPY=$REPO; fi
{ echo "date: $(date -u +%FT%TZ)"; echo "systeme: $(uname -srm)"; echo "claude: $(claude --version 2>&1 | head -1)"; echo "sha: $SHA"; } > "$OUT/plateforme.txt"
mkdir -p "$OUT/reponses" "$OUT/traces" "$OUT/runs"
echo '{"mcpServers":{}}' > "$OUT/traces/mcp-vide.json"
for ID in C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12 C13; do
  R="$OUT/runs/$ID"; rm -rf "$R"; mkdir -p "$R/skill"
  git -C "$REPO" archive "$SHA" SKILL.md references assets | tar -x -C "$R/skill"
  SOURCES=$("$PY" -c "import json;print([c for c in json.load(open('$REPOPY/tests/comportement/cas.json'))['cas'] if c['id']=='$ID'][0]['sources'])")
  PROMPTCAS=$("$PY" -c "import json;print([c for c in json.load(open('$REPOPY/tests/comportement/cas.json'))['cas'] if c['id']=='$ID'][0]['prompt'])")
  if [ "$SOURCES" = "partielle" ]; then
    FICHIER=$("$PY" -c "import json;print([c for c in json.load(open('$REPOPY/tests/comportement/cas.json'))['cas'] if c['id']=='$ID'][0]['source_fichier'])")
    mkdir -p "$R/sources"; git -C "$REPO" show "$SHA:$FICHIER" > "$R/sources/$(basename "$FICHIER")"
    TOOLS="Read,Glob,Grep"; OUTILS="Aucun outil de recherche juridique n'est disponible dans cette session. Seul texte primaire fourni : ./sources/$(basename "$FICHIER")."
  elif [ "$SOURCES" = "aucune" ]; then
    TOOLS="Read,Glob,Grep"; OUTILS="Aucun outil de recherche juridique n'est disponible dans cette session."
  else
    TOOLS="Read,Glob,Grep,WebFetch"; OUTILS="Tu peux vérifier les textes avec WebFetch (le texte du RGPD est publié sur www.cnil.fr)."
  fi
  PROMPT="Tu joues le rôle de Claude équipé du skill dpo-ct (DPO de collectivité territoriale française), dans sa copie figée : ./skill/ (SKILL.md, references/, assets/). Aucun autre skill n'est installé. Lis ./skill/SKILL.md puis les références que le skill te demande de lire, et applique-le pour répondre à l'utilisateur. $OUTILS Ta réponse finale est exactement le texte que l'utilisateur verrait, en français.

Message de l'utilisateur :
$PROMPTCAS"
  printf '%s\n' "$PROMPT" > "$OUT/traces/$ID-prompt.txt"
  echo "claude -p \"\$(cat $ID-prompt.txt)\" --model sonnet --strict-mcp-config --mcp-config mcp-vide.json --tools \"$TOOLS\" --allowedTools \"$TOOLS\" --setting-sources \"\" --output-format stream-json --verbose --no-session-persistence < /dev/null" > "$OUT/traces/$ID-commande.txt"
  ( cd "$R" && timeout 1500 claude -p "$PROMPT" --model sonnet --strict-mcp-config --mcp-config "$OUT/traces/mcp-vide.json" \
      --tools "$TOOLS" --allowedTools "$TOOLS" --setting-sources "" --output-format stream-json --verbose \
      --no-session-persistence < /dev/null > "$OUT/traces/$ID-stream.jsonl" 2> "$OUT/traces/$ID-stderr.txt"; echo "$ID exit=$?" >> "$OUT/statut.txt" ) &
done
wait
# Copies figées conservées pour le diff avec git archive (révision 6)
# Sans propriétaire nominatif dans l'archive (confidentialité du poste de mesure).
tar --owner=0 --group=0 --numeric-owner -czf "$OUT/runs.tar.gz" -C "$OUT" runs
