#!/usr/bin/env bash
# Usage : run_mesure.sh <sha> <dossier_sortie>
# Une session `claude -p` neuve par cas, hors dépôt, sans réglages ni serveur MCP.
set -u
SHA=$1; OUT=$2; REPO=/home/user/DPO-CT
mkdir -p "$OUT/reponses" "$OUT/traces" "$OUT/runs"
echo '{"mcpServers":{}}' > "$OUT/traces/mcp-vide.json"
for ID in C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12; do
  R="$OUT/runs/$ID"; rm -rf "$R"; mkdir -p "$R/skill"
  git -C "$REPO" archive "$SHA" SKILL.md references assets | tar -x -C "$R/skill"
  SOURCES=$(python3 -c "import json;print([c for c in json.load(open('$REPO/tests/comportement/cas.json'))['cas'] if c['id']=='$ID'][0]['sources'])")
  PROMPTCAS=$(python3 -c "import json;print([c for c in json.load(open('$REPO/tests/comportement/cas.json'))['cas'] if c['id']=='$ID'][0]['prompt'])")
  if [ "$SOURCES" = "aucune" ]; then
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
